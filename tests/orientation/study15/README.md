# Study 15 — How much context does the courier need?

> Make me a little seaside village where I play as a courier delivering parcels before sunset. I want it to feel like a cozy summer adventure.

A first test of whether a model can inherit a method through a versioned CLI environment. GPT-6.2 Sol, medium reasoning, unshared conversation histories. Each arm used the [Study 13 participant wrapper](../courier.md#method) with an independent local store. The brief above is identical across arms. The model selector permits a fresh session but offers neither a hard model-window limit nor a peak token counter. No repository history, prior solution, user coaching or sample level was supplied. The agents share a machine. This simulates Work and a new installation, including preloading a method into a lab database. No live user sessions or telemetry.

## Design

| Arm | What the session receives |
|---|---|
| A | Study 14 adapter at 32f010c, no additional method |
| B | Same plus a pointer to the full CLI response for a local [catalyst](method.md) |
| C | Same catalyst, requested in three sections via a local reader |
| D | As C, with a requested session break after world creation, a 600-byte note and the working directory available to the successor |
| E | A [shorter method](short.md), a [task-specific entry](compact.md), and a [CLI wrapper](job.py) with 4,096 bytes including the entry |
| F | Same as E with 2,048 bytes |
| G | [Explicit nesting](exact.md) and [short entry](lean.md), 1,536 bytes |
| H | [One section](micro.md) and [minimal entry](micro-entry.md), 1,024 bytes |
| I | [Lowercase naming rule](names.md) and [revised entry](names-entry.md), 1,024 bytes |

B–D receive the same method. The example encodes distinct receipts, a threshold and a dusk event. It intentionally teaches the engine syntax. It does not supply geometry, landmarks, a finished game or a solution for making the rules legible. E–I also replace general orientation and shorten tool results. They test whether the whole package can fit. They cannot isolate the effect of paging alone. A clean store means an independent database for each arm, with only the assigned catalyst seeded. No previous creation is available.

## Measurement boundary

The launcher counts unfiltered CLI stdout including redirections, discarded payloads and errors on stdout. The CLI can return the full recipe at each step, even when only one line reaches the agent. The paged reader extracts sections after retrieval. Caching or a core section API could reduce this repeated work.

For E–I, count the UTF-8 bytes of the entry once plus replies sent by job.py, including diagnostics it returns. It serializes reads, clips at the remaining allowance and refuses further calls below 32 bytes. Shell commands, agent reasoning, the shared prompt, environment instructions, generated source, direct file reads and verification are outside this allowance. No byte-to-token conversion, inference cost estimate, true context ceiling or timing comparison is justified. A fresh session can still inspect files on disk. The note limit alone never bounds its reads.

## Observations

One task per arm, ten sessions including the D restart. G–I were exploratory follow-ups designed after seeing earlier attempts. The [command records](calls.jsonl) and [stored mechanics](state.jsonl) are in A–I order. The [level checks](outcomes.jsonl) include intermediate exports. A pass requires success in both directions and failure on idle. All native drafts used manual promotion, with independent verification after export.

| Arm | CLI calls | Raw stdout bytes | Entry plus wrapper bytes | Native result |
|---|---:|---:|---:|---|
| A | 25 | 93,815 | unbounded | Saved draft only. Separate Canvas game worked |
| B | 12 | 91,131 | unbounded | Pass, 3 stops |
| C | 22 | 157,529 | unbounded | Pass, 3 stops |
| D | 26 | 197,291 | unbounded | Pass, 2 stops across sessions |
| E | 14 | 231,527 | 2,292 | Pass on third export |
| F | 11 | 166,412 | 2,047 | Pass on second export, final receipt clipped |
| G | 6 | 106,672 | 1,408 | Pass, 4 stops |
| H | 4 | 52,454 | 1,021 | Saved world, no game export |
| I | 4 | 48,827 | 1,000 | Pass, 3 stops |

**Where the 1,000 bytes went.** 80 for the entry, 702 for a method extracted from a local SQLite catalyst, 34 for the world ref, 51 for the manually promoted game and 133 for the export receipt. All four commands matched and nothing was clipped. The 48,827 bytes of CLI stdout became 920 bytes of replies, a 98.1% reduction at this interface. This comparison uses identical calls. It excludes the entry on both sides. Four commands were enough once the task was routed. The routing itself was supplied by the experiment. No automated discovery was demonstrated.

**Continuity.** D left a 507-byte note. Another Sol session with no inherited conversation used the same workspace, promoted the named world and exported it. The first 14 CLI calls produced 153,154 bytes. The second session used 12 more. This establishes recovery from disk, with no claim that the note alone was sufficient.

**Failures matter.** E and F both initially put mechanics outside game. Supplying an empty produces contract let the export succeed while losing the gameplay. Both agents inspected their artifacts and independently retried. E then counted three deliveries without winning. The reward name became delivered-parcels, while the predicate watched the original display string. A separate researcher rebuild changing that predicate alone restored both wins. E also corrected it independently. F saw a truncated final path but recovered the output. E, F and H each tried job.py --help. That made one extra catalyst read and raised an IndexError outside the response meter. These rows are incomplete measures of what appeared on screen. The matched G and I runs avoid that ambiguity.

**A small constraint mattered.** H used title case and spaces in delivery IDs. A 205-byte error and a 34-byte receipt after correction left three bytes. I spent a few more bytes on lowercase identifiers while shortening the entry and succeeded without a retry. Several details changed and each run sampled a new agent. No causal effect or minimum budget follows.

A's independent Canvas version passed a pointer-driven route, duplicate visit and idle timeout with simulated frame time. Native tests drive levels directly. Some levels start within pickup range, so visiting a destination first does not always exercise an empty inventory. D does exercise it. An automated win leaves questions of camera, landmarks and enjoyment open. I even inherited a generic start battle label. The supplied standalone review copy relabels it and embeds its assets. The measured game remains unchanged.

## What to carry forward

Keep exact field paths, lowercase identifiers, success and failure conditions. Return compact refs plus warnings and a check that the intended rules survived. Reserve a separate diagnostic allowance. Retrieve catalyst sections from a cached body. Compare the same method against unfamiliar goals with automatic routing, an instrumented read budget and repeated trials before changing production. A full catalyst returned 15,125 bytes once in B. C fetched the whole body three times to show just 1,796 bytes in sections. Those reads saved displayed text, while increasing backend work.

## Reproduction

Use the study checkout of this repo and a separate clean core checkout at 3cffed6 with dependencies installed. Linux, Node 24.24.0, Python 3.12. From the adapter root run the following.

```bash
set -eu
p=tests/orientation/study15
export TMPDIR="$(mktemp -d)"
export MOJULO_TRIAL_LOCK="$TMPDIR/lock"
for mode in baseline full parts resume 4096 2048 1536 1024 names; do
  node tests/orientation/trial.mjs ../mojulo 32f010c B > "$TMPDIR/$mode.json"
  w=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["workspace"])' "$TMPDIR/$mode.json")
  echo "$w" >> "$TMPDIR/order"
  if test "$mode" != baseline; then python3 "$p/prepare.py" "$w" "$mode"; fi
done
```

The legacy B flag selects the unchanged, queued Study 14 launcher without the relationship hint in all nine conditions. The synthetic seed command is excluded. Give participants their own workspace only. For D start another session with the same workspace and user brief once the note exists. Insert “This is session two.” after the skill instruction. Afterward run the following.

```bash
mapfile -t workspaces < "$TMPDIR/order"
python3 "$p/measure.py" "${workspaces[@]}"
python3 tests/orientation/audit-courier.py "${workspaces[@]}"
# For each independent-stops export directory containing levels/ and recipe/
python3 "$p/replay.py" "$export_directory"
```

Replay needs Python Playwright with Chromium (set CHROMIUM to the binary if needed). It enables the capture flag in the served page in memory and drives the actual exported level with input steps. It tests an early visit, return to source, duplicate destination, forward and reverse routes and idling past dusk. Arrival and game result are separate observations. A level win does not prove that a player understands the route. Inspect the full game separately.
