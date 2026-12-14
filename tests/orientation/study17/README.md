# Study 17 — Can Sol operate the game designer?

> Make me a little seaside village where I play as a courier delivering parcels before sunset. I want it to feel like a cozy summer adventure.

One fresh GPT-6.2 Sol session at medium reasoning. Same brief and [participant wrapper](../courier.md#method) as [Study 16](../study16/trial.md). Core 7c02826, adapter c3fd7f7, Node 24.24.0. The local [catalyst](studio.md) asks the agent to start with design_game, keep the same book and choose reversible details. No stock cast file, previous village, mid-run advice, forced approvals or 4 KiB limit. Quick remained available. The trial used an isolated synthetic store on shared hardware.

## What survived

| Layer | Observed result |
|---|---|
| Book | Sunset Post, Bramble Bay. One world with a glyph grid, a summer brief, top-down camera, travel feel, character direction and a main quest. |
| Character | A newly built and revised layered courier with windswept hair, warm red top, teal bottom, gait and actions. |
| Level | The runner made the harbor map with its hero and overhead controls. The 17:00 lighting request was advisory only on this map. |
| Contract | The quest requested three deliveries. The compiled level had one reach-exit at the tavern. A delivery power and quest prose did not create inventory, recipients, a receipt counter or a deadline. |
| Playable first turn | Sol added a browser renderer using its authored map recipe and a two-minute delivery game. It kept the book, hero, map, build script and source. The separate 2D draft uses E at numbered stops. Replaying the book alone cannot reconstruct this logic. |

The first run made the hero while motion and actions waited. After revisions the level was made, with the game still pending. Sol's first attempt to patch the generated level used an invalid failure result. A corrected update, a model export and a smaller design run ended with SIGKILL. Some reviewer work and participant jobs overlapped on shared hardware. The signal does not establish why they ended or a minimum RAM requirement. The original world, hero and level survived. The independent browser check of the 2D handoff verified walking, three deliveries, no duplicate credit, victory, restart and timeout.

## Cost boundary

[Launcher record](calls.json) shows 73 attempts including errors and killed calls. The entry measured 6,130 bytes and the recorded stdout totaled 292,494 bytes. Of this, 132,449 bytes came from 33 game vocabulary calls and 60,692 from nine design calls. Scripts are counted by invocation, even when they write much larger files. The prior 4 KiB ceiling covered a different projected interface. Raw output includes redirected and filtered content. It excludes source, direct file reads, reasoning and most application state. These observations cannot give a token count, peak context or minimum budget. One trial cannot establish whether the full path wins.

## Separate reviewer build

A copy of the original map with Sol's corrected intended hand-ins also failed to export here. The [proposed stops](proposed-stops.json) were lane positions, each 17 units from the nearest door with a radius of 7. This is a geometry check. No completed native run of that map was available.

The reviewer retained the same seeded tile kit, building types, courier, native inventory, messages and delivery logic in a shorter 7 × 4 grid in place of 13 × 11. The [revised stops](reviewed-stops.json) use the engine's door and outward direction, offset by 2 with radius 4. The round starts with three parcels, ends on three distinct receipts and times out at the standard 18:00 dusk event. A separate HTML overlay adds directions and a wider camera toggle. This build used a separate database with a prepared level manifest and core game creation and export functions. It is excluded from the agent outcome and cost totals.

Chromium walked the revised native level through its host shell. Capture mode alone bypasses game-init, so the test enabled deterministic stepping while preserving the normal shell handshake. The first check without the handshake started with zero parcels. On the corrected harness, both orders won. Revisiting the cottage after leaving it kept one receipt. Idling ended in failure at hour 18. A straight-line probe snagged leaving the cottage, so [the tested routes](routes.json) include the bend in the lane. No human enjoyment verdict was inferred.

## Repeat

From the adapter root with a clean sibling core checkout at 7c02826 and adapter history including c3fd7f7, run the following.

```bash
p=tests/orientation/study17
export TMPDIR="$(mktemp -d)"
node tests/orientation/trial.mjs ../mojulo c3fd7f7 B > "$TMPDIR/run.json"
w=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["workspace"])' "$TMPDIR/run.json")
python3 "$p/prepare.py" "$w"
```

Use the participant wrapper once with that workspace and the exact brief. After the session run `python3 "$p/measure.py" "$w"`. For a glyph level with planar circular deliveries, run `node "$p/anchors.mjs" ../mojulo path/to/level-manifest.json`. This diagnostic reads the same grid doors as the designer. It reports the nearest door, which may differ from the intended recipient.

## Next test

Before spending another render, compare each requested action with the mechanics actually present in the level, and return the map's named doors with the missing relationships. Check whether a fresh session can correct the book in place and preserve the result across a rebuild. Keep the existing Quick API available.
