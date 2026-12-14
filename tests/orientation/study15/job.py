"""Disposable CLI projection. Run in a trial workspace, serial calls only."""
import fcntl
import json
from pathlib import Path
import subprocess
import sys

script = Path('skill/SKILL.md')
cap = int(Path('limit').read_text())
log = Path('surface.jsonl').open('a+')
fcntl.flock(log, fcntl.LOCK_EX)
log.seek(0)
left = cap - script.stat().st_size - sum(json.loads(line)['sent'] for line in log)
if left < 32:
    sys.exit(2)
op, *args = sys.argv[1:]
tool = 'get_catalyst' if op != 'call' else args[0]
payload = '{"id":"distinct-stops"}' if op != 'call' else Path(args[1]).read_text()
r = subprocess.run(['.mojulo-runtime/bin/mojulo-work','call',tool,'--json',payload],capture_output=True)
try:
    data = json.loads(r.stdout)
except ValueError:
    data = None
if r.returncode or not isinstance(data,dict) or data.get('ok') is False:
    out = (r.stdout or r.stderr).decode(errors='replace')[:350]
elif op != 'call':
    out = data['fileText'].split('## '+op+'\n')[1].split('## ')[0].strip()
else:
    receipt = {k:data[k] for k in ['ok','ref','dir','warnings','errors'] if data.get(k)}
    if any(not a.get('audited') for a in data.get('audits',[])):
        receipt['unaudited'] = True
    out = json.dumps(receipt or data,ensure_ascii=False,separators=(',',':'))
raw = (out+'\n').encode()
sent = raw if len(raw)<=left else raw[:left-12].decode(errors='ignore').encode()+b' [clipped]\n'
log.write(json.dumps(dict(op=op,tool=tool,status=r.returncode,sent=len(sent),clipped=len(sent)<len(raw)))+'\n')
log.flush()
sys.stdout.buffer.write(sent)
sys.exit(r.returncode)
