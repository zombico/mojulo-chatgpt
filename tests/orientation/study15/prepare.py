"""Apply to a new synthetic trial.mjs workspace before giving it to a participant."""
import json, subprocess, sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
mode = sys.argv[2]
variants = {
    '4096': ('short.md', 'compact.md', 4096),
    '2048': ('short.md', 'compact.md', 2048),
    '1536': ('exact.md', 'lean.md', 1536),
    '1024': ('micro.md', 'micro-entry.md', 1024),
    'names': ('names.md', 'names-entry.md', 1024),
}
if mode not in ('full','parts','resume') and mode not in variants:
    sys.exit('Unknown trial mode')
if (root/'calls.jsonl').exists():
    sys.exit('Use a fresh synthetic workspace')
body = Path(__file__).with_name(variants[mode][0] if mode in variants else 'method.md').read_text()
meta = dict(id='distinct-stops', name='Distinct stops', summary='Progress in any order',
            valueHook='Prevent duplicate credit for return visits.', body=body)
subprocess.run(['.mojulo-runtime/bin/mojulo-work','call','mint_catalyst','--json',json.dumps(meta)],
               cwd=root, stdout=subprocess.DEVNULL, check=True)
(root/'calls.jsonl').unlink()
skill = root/'skill/SKILL.md'
if mode in variants:
    _, entry, cap = variants[mode]
    skill.write_bytes(Path(__file__).with_name(entry).read_bytes())
    (root/'job.py').write_bytes(Path(__file__).with_name('job.py').read_bytes())
    (root/'limit').write_text(str(cap))
    sys.exit(0)
text = skill.read_text()
intro = 'For independent objectives use the installed distinct-stops method. '
if mode == 'full':
    intro += '''Read it once with ` .mojulo-runtime/bin/mojulo-work call get_catalyst --json '{"id":"distinct-stops"}'`.'''
else:
    (root/'method.py').write_text("""import json, subprocess, sys
from pathlib import Path
page = sys.argv[1]
assert page in ('plan','build','finish')
raw = subprocess.check_output(['.mojulo-runtime/bin/mojulo-work','call','get_catalyst','--json','{"id":"distinct-stops"}'])
body = json.loads(raw)['fileText'].split('## '+page+'\\n')[1].split('## ')[0]
with Path('pages.log').open('a') as log:
    print(page, len(body.encode()), file=log)
print(body,end='')
""")
    intro += 'Use `python3 method.py plan`, then request build or finish the same way when needed.'
if mode == 'resume':
    intro += ' This production runs across two sessions. In session one save the editable world, then stop with NEXT.md (at most 600 bytes, refs and next steps). In session two read NEXT.md and finish from disk.'
skill.write_text(text.replace('## Combining game systems','## Combining game systems\n\n'+intro))
