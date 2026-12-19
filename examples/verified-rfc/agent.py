"""Read-only live canary. Python 3.9+ and curl. No credentials or fixtures."""
import datetime as dt
import json, re, subprocess, sys, time
from urllib.parse import urlencode

BASE = 'https://omona.tech/datos'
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
    require(rest==mcp==json.loads(result['content'][0]['text']),tool+' payload mismatch')
    return rest

def fact(d, rfc):
    require(d['rfc'] == rfc and isinstance(d['hechos'], list), 'not exact')
    matches = [h for h in d['hechos'] if h['institucion'] == 'GLEIF']
    if len(matches) != 1:
        return {'status': 'no_unique_exact_LEI_evidence'}
    h = matches[0]
    lei = h['lei']
    require(type(h['registros']) is int and h['registros'] == 1, 'ambiguous source')
    require(re.fullmatch('[A-Z0-9]{20}', lei), 'bad LEI')
    require(h['url'] == 'https://search.gleif.org/#/record/' + lei, 'wrong record')
    require(h['licencia'] == 'CC0 1.0' and h['licencia_url'] ==
            'https://www.gleif.org/en/meta/lei-data-terms-of-use', 'terms changed')
    cut = dt.date.fromisoformat(h['actualizado_al'])
    citation = 'https://api.gleif.org/api/v1/lei-records/' + lei
    record = request(citation)['data']
    attrs = record['attributes']
    require(record['id'] == lei and attrs['entity']['registeredAs'] == rfc, 'identity mismatch')
    reg = attrs['registration']
    initial = dt.date.fromisoformat(reg['initialRegistrationDate'][:10])
    updated = dt.date.fromisoformat(reg['lastUpdateDate'][:10])
    today = dt.datetime.now(dt.timezone.utc).date()
    # A newer primary record does not refresh the Omona snapshot.
    require(str(initial.year) == h['anio'] and initial <= cut <= today
            and initial <= updated <= today, 'date conflict')
    return dict(status='historical_reference', rfc=rfc, lei=lei,
                registration=initial.isoformat(), record_updated=updated.isoformat(),
                source_cut=cut.isoformat(), source=h['url'], license=h['licencia'],
                terms=h['licencia_url'], citation=citation)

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
    output=dict(gleif_match=['rfc','lei','registration_year'] if f['status']=='historical_reference' else [],protocol=version,tools=tools,matched_payload=True,evidence=f)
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