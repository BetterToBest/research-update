import json, subprocess, sys
def get(u):
    return json.loads(subprocess.check_output(['curl','-s','-g',u]))
d = get('https://api.osf.io/v2/nodes/7v5ur/files/osfstorage/')
fold = [x for x in d['data'] if x['attributes']['name']=='recovered-results-2026-11-28'][0]
u = fold['relationships']['files']['links']['related']['href'] + '?page[size]=100'
out = []
while u:
    d = get(u)
    for x in d['data']:
        a = x['attributes']; out.append({'name':a['name'],'size':a['size'],'sha256':a['extra']['hashes'].get('sha256'),'dl':x['links'].get('download')})
    u = d['links'].get('next')
json.dump(out, open(sys.argv[1],'w'), indent=0)
print(len(out))
