"""List saved and exported mechanics for disposable Study 14 trials only."""
import json
from pathlib import Path
import sqlite3
import sys


def mechanics(value):
    if isinstance(value, dict):
        rules = value.get("mechanics")
        if isinstance(rules, list):
            for rule in rules:
                if isinstance(rule, dict) and "kind" in rule:
                    yield rule["kind"]
        for child in value.values():
            yield from mechanics(child)
    elif isinstance(value, list):
        for child in value:
            yield from mechanics(child)


def inspect(root):
    data = root.resolve() / ".mojulo/data"
    uri = (data / "mojulo-lite.db").as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        manifests = [json.loads(raw) for (raw,) in db.execute(
            "SELECT manifest_json FROM sketches ORDER BY id")]
    stages = sorted(f for f in (data / "outcomes").glob("*/recipe/*.json") if f.name != "game.json")
    return {
        "sketches": len(manifests),
        "quick": [m["quick"]["goal"] for m in manifests if m.get("quick", {}).get("goal")],
        "storedMechanics": list(mechanics(manifests)),
        "exportedLevels": [list(mechanics(json.loads(f.read_text()))) for f in stages],
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Pass trial workspace paths in participant order")
    for workspace in sys.argv[1:]:
        print(json.dumps(inspect(Path(workspace))))
