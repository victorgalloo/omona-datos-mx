"""Check one public corporate reference via Omona REST, MCP and GLEIF."""
import json
import sys
from pathlib import Path


def verify():
    if len(sys.argv) != 1:
        raise ValueError('fixed public example only')
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from importlib import import_module
    client = import_module('agent')
    if Path(client.__file__).resolve() != Path(__file__).resolve().with_name('agent.py'):
        raise ImportError('unexpected client')
    client.BASE = 'https://omona.tech/datos'
    report = client.lookup('BIM011108DJ5')
    fact = report['evidence']
    if fact['status'] != 'historical_reference':
        raise ValueError('no unique reference')
    record = client.request(fact['citation'])['data']
    attrs = record['attributes']
    if (record['id'] != fact['lei'] or
            attrs['entity']['registeredAs'] != fact['rfc'] or
            attrs['registration']['initialRegistrationDate'][:10] != fact['registration']):
        raise ValueError('primary record mismatch')
    report['gleif_match'] = ['rfc', 'lei', 'registration']
    return report


if __name__ == '__main__':
    try:
        print(json.dumps(verify(), indent=2))
    except Exception as error:
        sys.exit('Sin verificar / Unverified: ' + type(error).__name__)