"""Summarize synthetic launcher calls and saved outputs, excluding any personal content."""
import json
from pathlib import Path
import sqlite3
import sys

root = Path(sys.argv[1]).resolve()
raw = [json.loads(line) for line in (root / 'calls.jsonl').read_text().splitlines()]
calls = [{k: row[k] for k in ('command', 'card', 'listed', 'status', 'stdout', 'stderr') if k in row}
         for row in raw]
def bucket(row):
    command = row['command']
    if command == 'call design_game':
        return 'design'
    if command == 'call get_game_vocab':
        return 'vocabulary'
    if command in ('orient', 'call get_catalyst') or command.startswith('help'):
        return 'orientation'
    return 'other'


totals = {}
for row in calls:
    group = totals.setdefault(bucket(row), dict(calls=0, stdout=0, failed=0))
    group['calls'] += 1
    group['stdout'] += row['stdout']
    group['failed'] += int(row['status'] != 0)

db = (root / '.mojulo/data/mojulo-lite.db').as_uri()
with sqlite3.connect(db + '?mode=ro', uri=True) as conn:
    stored = dict(conn.execute('SELECT kind, COUNT(*) FROM sketches GROUP BY kind'))
print(json.dumps(dict(entryBytes=(root / 'skill/SKILL.md').stat().st_size,
                      rawStdout=sum(c['stdout'] for c in calls), totals=totals,
                      stored=stored, calls=calls), indent=2))
