"""Read one historical reference in local PySpark or Snowpark. No remote sessions."""
import sys
from agent import lookup, require

FIELDS = ['rfc', 'lei', 'registration', 'record_updated', 'source_cut', 'citation', 'license', 'terms']


def read_local(engine, key):
    require(engine in ('spark', 'snowpark'), 'unknown engine')
    fact = lookup(key)['evidence']
    require(fact['status'] == 'historical_reference', 'no unique evidence')
    row = tuple(fact[field] for field in FIELDS)
    if engine == 'spark':
        from pyspark.sql import SparkSession
        session = (SparkSession.builder.master('local[1]').appName('OmonaLocal')
                   .config('spark.ui.enabled', 'false')
                   .config('spark.driver.host', '127.0.0.1')
                   .config('spark.driver.bindAddress', '127.0.0.1').getOrCreate())
        close = session.stop
    else:
        from snowflake.snowpark import Session
        session = Session.builder.config('local_testing', True).config('disable_local_testing_telemetry', True).create()
        close = session.close
    try:
        frame = session.createDataFrame([row], FIELDS) if engine == 'spark' else session.create_dataframe([row], schema=FIELDS)
        rows = frame.filter(frame['rfc'] == key).select(*FIELDS).collect()
        require([tuple(r) for r in rows] == [row], 'round trip failed')
        return fact['source_cut']
    finally:
        close()


if __name__ == '__main__':
    print(sys.argv[1], 'local read OK; source_cut:', read_local(*sys.argv[1:]))
