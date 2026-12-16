"""Read-only live canary. Python 3.9+ and curl. No credentials or fixtures."""
import datetime as dt
import json, re, subprocess, sys, time
from urllib.parse import urlencode

BASE = 'https://omona-datos-mx.victor-3aa.workers.dev'
PAT = re.compile('[A-ZÑ&]{3}[0-9]{6}[A-Z0-9]{3}')
LOG = []
HEADERS = []

def require(ok, label):
    if not ok:
        raise ValueError(label)

def request(url, payload=None, text=False):
    command = ['curl','-q','-sS','--max-time','25','--proto','=https','-A','Omona-Agent-Kit/0.1','-w','\n%{http_code}']
    if payload:
        command += ['-H','Content-Type: application/json','-H','Accept: application/json, text/event-stream','--data-binary','@-'] + HEADERS
    start = time.monotonic()
    res = subprocess.run(command+[url],input=json.dumps(payload).encode() if payload else b'',capture_output=True)
    body, _, status = res.stdout.rpartition(b'\n')
    LOG.append([url,(payload or {}).get('method'),status.decode(),round((time.monotonic()-start)*1000)])
    require(not res.returncode and status in (b'200',b'202',b'204'), 'transport failure')
    if text or not body:
        return body.decode()
    return json.loads(body)

def rpc(method, params):
    msg={'jsonrpc':'2.0','method':method,'params':params}
    if not method.startswith('notifications/'):
        msg['id']=len(LOG)+1
    out=request(BASE+'/mcp',msg)
    if 'id' in msg:
        require(out['id']==msg['id'] and 'error' not in out, 'RPC error')
        return out['result']

def both(tool, **args):
    rest=request(BASE+'/v1/'+tool+'?'+urlencode(args))
    result=rpc('tools/call',{'name':tool,'arguments':args})
    require(not result.get('isError'), 'tool error')
    mcp=result['structuredContent']
    require(rest==mcp,tool+' payload mismatch')
    return rest

def fact(d, rfc):
    require(d['consulta']=='rfc' and d['rfc']==[rfc], 'not exact')
    if d['encontrado'] is False and d['resultados']==[] and d['fuentes_consultadas']:
        return {'status':'not_observed_in_results','compliance':None}
    require(d['encontrado'] is True,'unknown coverage')
    matches=[(s,x) for s in d['resultados'] if s['fuente']=='gleif-lei-mexico' for x in s['tablas']['entidades'] if x.get('rfc')==rfc]
    if len(matches)!=1:
        return {'status':'no_unique_exact_LEI_evidence'}
    s,x=matches[0]
    require(s['registros']==s['registros_totales']==1,'incomplete or ambiguous source')
    require(s['licencia']['nombre']=='CC0 1.0' and x['corte']==s['corte'],'scope changed')
    require(re.fullmatch('[A-Z0-9]{20}',x['lei']),'bad LEI')
    dates=[dt.date.fromisoformat(x[k]) for k in ('fecha_alta_lei','fecha_ultima_actualizacion','corte')]
    require(dates==sorted(dates) and dates[-1]<=dt.datetime.now(dt.timezone.utc).date(),'date conflict')
    return dict(status='historical_reference',rfc=rfc,lei=x['lei'],registration=x['fecha_alta_lei'],record_updated=x['fecha_ultima_actualizacion'],source_cut=s['corte'],source=s['liga_oficial'],license=s['licencia']['nombre'],terms=s['licencia']['liga'],citation='https://api.gleif.org/api/v1/lei-records/'+x['lei'])

def lookup(key):
    require(PAT.fullmatch(key), 'exact corporate RFC required')
    dt.datetime.strptime(key[3:9], '%y%m%d')
    LOG.clear()
    HEADERS.clear()
    init=rpc('initialize',{'protocolVersion':'2025-06-18','capabilities':{},'clientInfo':{'name':'omona-canary','version':'0.1.0'}})
    version=init['protocolVersion']
    require(version in ('2025-03-26','2025-06-18','2025-11-25'),'unsupported protocol')
    HEADERS.extend(['-H','MCP-Protocol-Version: '+version])
    rpc('notifications/initialized',{})
    tools=[v['name'] for v in rpc('tools/list',{})['tools']]
    require('empresa' in tools,'missing tool')
    data=both('empresa',rfc=key)
    f=fact(data,key)
    output=dict(protocol=version,tools=tools,matched_payload=True,evidence=f)
    output['checked_utc']=dt.datetime.now(dt.timezone.utc).isoformat()
    return output

if __name__=='__main__':
    try:
        require(len(sys.argv)==2,'one RFC required')
        report=lookup(sys.argv[1])
    except Exception as e:
        print(json.dumps({'failure':type(e).__name__,'status':'abstain'}),file=sys.stderr)
        sys.exit(1)
    print(json.dumps(report,indent=2,ensure_ascii=False))
    sys.exit(0 if report['evidence']['status']=='historical_reference' else 2)
