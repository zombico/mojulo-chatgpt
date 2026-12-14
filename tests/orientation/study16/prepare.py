"""Seed a disposable Study 16 trial. Uses the Study 15 CLI projection."""
import json
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
previous = here.parent / 'study15'
root = Path(sys.argv[1]).resolve()
arm = sys.argv[2]
if arm not in ('A', 'B', 'C') or (root / 'calls.jsonl').exists():
    sys.exit('Expected a new study workspace and A, B or C')
body = (previous / 'names.md').read_text().replace('type:"walk"', 'type:"platform",move:"world",speed:5')
entry = (previous / 'names-entry.md').read_text()
if arm != 'A':
    subprocess.run(['node', str(here / 'cast.mjs'), sys.argv[3], str(root)], check=True)
    pages = (here / 'pages.md').read_text()
    if arm == 'B':
        body += pages.replace('## ', '')
    else:
        body += pages
        entry += (here / 'select.md').read_text()
meta = dict(id='distinct-stops', name='Distinct stops', summary='Progress in any order',
            valueHook='Prevent duplicate credit for return visits.', body=body)
subprocess.run(['.mojulo-runtime/bin/mojulo-work', 'call', 'mint_catalyst', '--json',
                json.dumps(meta)], cwd=root, stdout=subprocess.DEVNULL, check=True)
(root / 'calls.jsonl').unlink()
(root / 'skill/SKILL.md').write_text(entry)
(root / 'job.py').write_bytes((previous / 'job.py').read_bytes())
(root / 'limit').write_text('4096')
