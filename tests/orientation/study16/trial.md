# Study 16 — What did a fresh session add to the courier round?

> Make me a little seaside village where I play as a courier delivering parcels before sunset. I want it to feel like a cozy summer adventure.

Three independent GPT-6.2 Sol sessions, medium reasoning, using the [Study 13 participant wrapper](../courier.md#method). Each worked uninterrupted in a fresh local store. We measured the first turn, including self-corrections. No user data or live plugin traffic.

## What changed

All arms got the [Study 15 mechanical method](../study15/names.md) with the same north-up platform controls from the [pilot](README.md). Each had 4,096 bytes for its entry and projected CLI replies. No arm used quick game. Each directly composed a controllable world, created a game and exported it.

- A got only the common method.
- B got [four additional sections](pages.md) in the same read.
- C got the same sections on demand and a [short instruction](select.md) to connect a feeling to player observations. It requested voice, cast, motion and place in that order. The logs establish request order only.
- B and C each had a 29,613-byte [stock figure](cast.mjs) extracted from the same version of Mojulo. Its JSON was available locally for programmatic inclusion. This is a proposed convenience for the lab, not a shipped command. Neither session received a village, dialogue, route or palette.

## Observations

| First turn | Guidance bytes | Entry + replies | Raw CLI stdout | Calls | Stops | Idle loss (simulation seconds) |
|---|---:|---:|---:|---:|---:|---:|
| A · Postcards from Pebble Bay | 807 | 1,241 | 116,382 | 7 | 3 | 101 |
| B · Sunpost Bay | 2,011 | 2,339 | 199,506 | 5 | 3 | 91 |
| C · Sunset Post | 2,175 | 2,824 | 229,003 | 9 | 3 | 121 |

Guidance counts the entry and method pages. The next column also counts receipts and diagnostics. [Command records](calls.jsonl) exclude setup. No clipped replies or unpaired calls. Shell work, source, direct file reads, verification, the brief and model reasoning are outside the budget. These are neither inference token counts nor a context-window measurement.

All three native levels won in both tested orders and lost at dusk when idle. A made a striped lighthouse, planters and three colored stops. Its final clock start of 480 is invalid in hours and fell back to 08:00. Its separate HTML adds instructions outside the stored recipe. The native shell still says “start battle.”

B connected a lantern delivery to fishing boats finding their way home. C tied bread, a sail and seeds to a picnic, a voyage and a night garden. Both used the animated lead and a delivery counter. All three reply flags fired in both orders for each richer village. A flag cannot tell us whether the player had time to read the last line. Promised events after dusk are dialogue, with no playable evening chapter.

Both richer sessions tried movement. The engine already ran mover, but core 3cffed6 rejected that rule at authoring. Each session removed it to export. Keep that loss in the original results. In a separate repair we reinstated only the movement rules from their own generators and checked that removing those rules reproduced their original world inputs exactly. B used seven foam strips and six boat parts. C used nine boat parts and seven gulls. Neither repair counts as a fresh session.

## Interpretation

B added 1,204 guidance bytes over A. C read everything, costing another 164 guidance bytes over B. The remaining 321 bytes of the difference between B and C came from tool responses. Five reads of the same underlying catalyst in C emitted 77,245 raw bytes before projection. Keep small, broadly useful guidance together for this brief. Test selective loading on a much larger menu with irrelevant options and cache identical reads locally.

One example per condition cannot separate the effect of the stock figure from guidance, establish equivalence between B and C or measure enjoyment. C also changed the framing instruction. For player review ask what each delivery changed, what the player remembers about the village and whether they could see the sea from the starting view. Avoid previewing the intended answer.

## Repeat

Use core 3cffed6 for the original authoring constraint and adapter 164a513 for bootstrap. Run from the adapter root with this study present and a clean sibling core checkout.

```bash
p=tests/orientation/study16
export TMPDIR="$(mktemp -d)"
export MOJULO_TRIAL_LOCK="$TMPDIR/lock"
for arm in A B C; do
  node tests/orientation/trial.mjs ../mojulo 164a513 B > "$TMPDIR/$arm.json"
  w=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["workspace"])' "$TMPDIR/$arm.json")
  python3 "$p/prepare.py" "$w" "$arm" ../mojulo
done
```

Use only the corresponding workspace for each session. The B launcher flag selects the queued runner across all three arms. Supply the identical brief above. Use [measure](../study15/measure.py) with each workspace path and letter, and [replay](../study15/replay.py) with each final export root. The replay uses Chromium and mirrors the engine's invalid clock fallback. It drives the level directly, including a premature stop and a return visit. Check the launch screen and keyboard separately.

## Repair check

[Core 7c02826](https://github.com/zombico/mojulo/commit/7c028263da5a246bbf11290a1eaa89e2a461a4cf) admits the existing mover rule. [Replay summaries](replays.jsonl) label the repaired copies Bm and Cm. Both kept the same route times, reply flags and idle outcome as their respective originals. Chromium position samples 800 ms apart showed changes on 13/13 moving entities in Bm and 16/16 in Cm. The [direction probe](directions.py) passed for the standalone A, Bm and Cm files. The latter two inline their exported level and assets for offline play.

## Camera check

At 780 × 430 neither restored game showed the sea from spawn after 90 simulation steps at 30 Hz. Without moving the player, changing overhead distance from 14 to 30 and advancing another 90 steps revealed the coastline and multiple buildings in both. The courier also became smaller. This was a reviewer experiment outside the original budget. A useful next question for an agent is whether to open wide and then come closer for play.
