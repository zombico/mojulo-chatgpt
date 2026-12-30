---
name: mojulo
description: Build, edit and export deterministic 3D objects, walkable worlds and games by running Mojulo locally in ChatGPT Work. Use for procedural 3D modeling, cities, rooms, worlds, game levels, 3D-printable objects, or GLB, HTML, STL, 3MF and bundle exports.
---

# Mojulo 4.0 RC for Work

Use only the local evaluation kit `Mojulo-4.0.0-rc.3.f06b.1.zip`. The creator supplies the archive once per workspace. Use Node 24, npm and Python 3.12 in Linux x64 with glibc. Keep the normal runtime, home and all existing work intact.

## Start or resume

Run the packaged `scripts/candidate.sh` with Bash. Pass the absolute workspace directory first and the absolute kit ZIP path on first use. The script verifies the archive, installs the bundled packages offline and returns the launcher location. On later visits pass just the workspace. If a prerequisite or the kit is missing, explain which one. Never substitute npm latest, run the production bootstrap, upgrade an existing runtime or silently reset work.

From that workspace use these launchers throughout the task.

```sh
bin="$PWD/.mojulo-rc/4.0.0-rc.3.f06b.1/bin"
"$bin/mojulo-work" --version
"$bin/mojulo-world" --version
"$bin/mojulo-work" orient
```

Both versions must be 4.0.0-rc.3.f06b.1. The two commands share only this candidate's workspace state. The host is ChatGPT Work.

## Create or continue

Follow the installed orientation. For an existing design use `"$bin/mojulo-work" script recipes --list` then `--show REF`. For ongoing play use `"$bin/mojulo-work" call prime_world --json '{"op":"list"}'`. Check runtime availability, inspect the relevant save, and respect its tick and revision. Keep the original ref and preserve earlier decisions. Ask the creator if the choice between plausible projects or changes matters.

Use `"$bin/mojulo-work" help TOOL` and `"$bin/mojulo-work" call TOOL --json @args.json` as needed. Verify the file contents and requested change before reporting success. Deliver the actual file through Work with the matching recipe or checkpoint, ref and version. Use `"$bin/mojulo-world" --studio NAME export FILE.html` for portable play progress. Keep unrelated projects, private backups and runtime caches out of the handoff. Report any warnings and distinguish a finished export from a visual check.
