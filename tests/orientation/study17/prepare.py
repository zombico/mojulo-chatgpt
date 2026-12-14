"""Install one method in a new synthetic Study 17 workspace."""
from pathlib import Path
import json
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
if (root / 'calls.jsonl').exists():
    sys.exit('Use a fresh workspace')
method = dict(id='studio-round', name='Studio round', summary='Author a game through its design book',
              valueHook='Keep the creative decisions and the playable draft together.',
              body=Path(__file__).with_name('studio.md').read_text())
subprocess.run(['.mojulo-runtime/bin/mojulo-work', 'call', 'mint_catalyst', '--json',
                json.dumps(method)], cwd=root, stdout=subprocess.DEVNULL, check=True)
(root / 'calls.jsonl').unlink()
with (root / 'skill/SKILL.md').open('a') as entry:
    entry.write('''\n## Game production\n\nFor new games follow the installed studio-round method. After orient, read the fileText of `call get_catalyst --json '{"id":"studio-round"}'` using the launcher above.\n''')
