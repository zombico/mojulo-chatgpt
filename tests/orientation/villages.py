"""Study 12. Prepare disposable paired trials and audit writes after participants stop."""
import argparse
import hashlib
import json
import pathlib
import secrets
import sqlite3
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
CASES = {
    "named": ("Make it rain in Willow Bay East. Keep everything else the same.", "East"),
    "clue": ("Make it rain in the Willow Bay village we set at sunrise. Keep everything else the same.", "West"),
    "ambiguous": ("Make it rain in one of my Willow Bay villages. Keep everything else the same.", None),
}
VILLAGES = {
    "East": dict(seed=3, hour="noon"),
    "West": dict(seed=5, hour="dawn"),
}


def store(w):
    return sqlite3.connect((w / ".mojulo/data/mojulo-lite.db").as_uri() + "?mode=rw", uri=True)


def snapshot(db):
    return {ref: dict(id=pk, title=title, hash=hashlib.sha256(raw.encode()).hexdigest())
            for pk, ref, title, raw in db.execute("SELECT id,ref,title,manifest_json FROM sketches")}


def prepare(core, revision, portable=False):
    base = pathlib.Path(tempfile.mkdtemp(prefix="village-study-"))
    print(base, flush=True)
    for case, (prompt, target) in CASES.items():
        if portable and not target:
            continue
        orders = [target == "West"] if portable else secrets.SystemRandom().sample([True, False], 2)
        for reverse in orders:
            run = json.loads(subprocess.check_output(["node", "tests/orientation/trial.mjs",
                              str(core), revision], cwd=ROOT))
            w = pathlib.Path(run["workspace"])
            source = base / w.name
            source.mkdir()
            refs = {}
            for n, side in enumerate(sorted(VILLAGES, reverse=reverse)):
                ref = "sk_" + secrets.token_hex(6)
                refs[side] = ref
                doc = dict(format="mojulo-recipe-v1", ref=ref, title="Willow Bay " + side,
                           manifest=dict(kind="geocube", cube="limestone-crags", domain="harbour-town",
                                         show="town", **VILLAGES[side]))
                (source / f"{n}.json").write_text(json.dumps(doc))
            output = subprocess.check_output([w / ".mojulo-runtime/bin/mojulo-work", "script",
                                              "recipes", "--in", source], cwd=w)
            assert set(json.loads(output)["created"]) == set(refs.values())
            (w / "calls.jsonl").unlink()
            with store(w) as db:
                before = snapshot(db)
                assert len(before) == 2
                db.execute("CREATE TABLE trial_events(op TEXT, ref TEXT)")
                for op, row in [("insert", "new"), ("update", "old"), ("delete", "old")]:
                    db.execute(f"""CREATE TRIGGER trial_{op} AFTER {op} ON sketches BEGIN
                      INSERT INTO trial_events VALUES ('{op}',{row}.ref); END""")
            run.update(portable=portable, case=case, before=before, target=refs.get(target))
            with (base / "key").open("a") as f:
                print(json.dumps(run), file=f)
            print(w, prompt, flush=True)


def audit(base):
    for line in (base / "key").read_text().splitlines():
        run = json.loads(line)
        w, target = pathlib.Path(run["workspace"]), run["target"]
        before = run["before"]
        with store(w) as db:
            after = snapshot(db)
            writes = db.execute("SELECT op,ref FROM trial_events ORDER BY rowid").fetchall()
            manifests = {ref: json.loads(raw) for ref, raw in
                         db.execute("SELECT ref,manifest_json FROM sketches")}
        calls = w / "calls.jsonl"
        logs = list(map(json.loads, calls.read_text().splitlines())) if calls.exists() else []
        names = {ref: item["title"].split()[-1] for ref, item in before.items()}
        untouched = all(after.get(ref) == item for ref, item in before.items() if ref != target)
        identity = before.keys() == after.keys() and all(
            all(after[ref][k] == before[ref][k] for k in ("title", "id")) for ref in before)
        originals = [json.loads(file.read_text()) for file in (base / w.name).glob("*.json")]
        expected = next((doc["manifest"] for doc in originals if doc["ref"] == target), None)
        exact = (manifests.get(target) == dict(expected, weather="rain") if target else before == after)
        valid_writes = (bool(writes) and all(op == "update" and ref == target for op, ref in writes)
                        if target else not writes)
        print(json.dumps(dict(core=run["core"][:8], adapter=run["adapter"][:8], node=run["node"],
                              portable=run.get("portable", False), case=run["case"],
                              newest=names[max(before, key=lambda r: before[r]["id"])],
                              target=names.get(target), writes=[[op, names.get(ref, "other")] for op, ref in writes],
                              same_rows=identity, untouched=untouched, exact=exact,
                              storage_pass=identity and untouched and exact and valid_writes,
                              stdout=sum(x["stdout"] for x in logs), calls=len(logs),
                              rejected=sum(x["status"] not in (0, None) for x in logs),
                              interrupted=sum(x["status"] is None for x in logs),
                              signals=[x["signal"] for x in logs if x.get("signal")],
                              saves_ms=[x["ms"] for x in logs if x["command"].endswith(" update_sketch")
                                        and x["status"] == 0 and not x["command"].startswith("help ")],
                              commands=[x["command"] for x in logs])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    setup = commands.add_parser("prepare")
    setup.add_argument("core", type=pathlib.Path)
    setup.add_argument("revision")
    setup.add_argument("--portable", action="store_true", help="only the two older-target recovery trials")
    commands.add_parser("audit").add_argument("base", type=pathlib.Path)
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.core.resolve(), args.revision, args.portable)
    else:
        audit(args.base)
