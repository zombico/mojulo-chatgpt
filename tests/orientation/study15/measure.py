"""Pass nine synthetic trial paths in order. No application telemetry."""
import hashlib
import json
from pathlib import Path
import sys


def load(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def measure(root, arm):
    skill = (root/'skill/SKILL.md').read_bytes()
    calls = load(root/'calls.jsonl')
    surface = load(root/'surface.jsonl')
    pages = (root/'pages.log').read_text().splitlines() if (root/'pages.log').exists() else []
    events = [{k:v for k,v in row.items() if k not in ('ms','queued','group')} for row in calls]
    result = dict(arm=arm,skillBytes=len(skill),skillHash=hashlib.sha256(skill).hexdigest(),
                  rawStdout=sum(row['stdout'] for row in calls),commands=events)
    if pages:
        result['pages'] = pages
    if (root/'NEXT.md').exists():
        result['handoffBytes'] = (root/'NEXT.md').stat().st_size
    if (root/'limit').exists():
        result['cap'] = int((root/'limit').read_text())
        result['projectedWithSkill'] = len(skill)+sum(s['sent'] for s in surface)
        result['surface'] = surface
        assert result['projectedWithSkill']<=result['cap']
        result['unmatchedRawCalls'] = len(events)-len(surface)
        result['callSequenceMatched'] = [e['command'] for e in events] == ['call '+s['tool'] for s in surface]
    return result


if __name__=='__main__':
    for label,folder in zip('ABCDEFGHI',sys.argv[1:],strict=True):
        print(json.dumps(measure(Path(folder),label)))
