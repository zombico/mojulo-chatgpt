# Study 14 — Finding a second mechanic

> Make me a little seaside village where I play as a courier delivering parcels before sunset. I want it to feel like a cozy summer adventure.

Can a fresh agent find a way to go beyond collecting objects and retain the result in editable Mojulo recipes?

## Conditions

- **A** is the historical draft-first group D–F from [Study 13](courier.md), before the additional vocabulary instructions. All three exported a collection level. Their courier games depended on custom source. The older logs did not capture individual vocabulary IDs.
- **B** uses the Work instructions at c177cc7. They suggest looking up missing actions in the mechanic or rail listing.
- **C** uses the same instructions and adds a 545-byte [map](relations.txt) to successful orientation and forward_context output. The test launcher appends it after core responds because agents can go directly from orientation to a known tool. This tests exposure to the map, not whether agents will fetch forward_context unaided. The map names relevant cards and explains an option absent from the deliver card. The setup cannot isolate the effect of that option from the rest of the map.

Ten new GPT-6.3 Astra sessions ran in separate stores with core f4254c29 and Node 24.24.0. We used the Study 13 wrapper and identical prompt. No participant received a follow-up, user decision, reference image or example game. No production monitoring. The local instrumented launcher lives only in disposable trials.

## Reproduction

Use Linux with flock, a clean core checkout with dependencies installed, and the adapter root as the current directory.

```sh
run=$(mktemp -d)
export MOJULO_TRIAL_LOCK="$run/lock"
for group in B C C B B C B C C B; do
  node tests/orientation/trial.mjs ../mojulo c177cc7 "$group"
done | tee "$run/key"
```

Give each new agent only its workspace and the [same participant instructions](courier.md#method). Keep the key private. After all ten participants finish, from the adapter root run the following with those ten paths in preparation order.

```sh
set -- "$w1" "$w2" "$w3" "$w4" "$w5" "$w6" "$w7" "$w8" "$w9" "$w10"
node tests/orientation/summarize-trial.mjs "$@"
python3 tests/orientation/audit-courier.py "$@"
```

Trials 1–6 started concurrently. Trials 7–10 used the lock from the start. After SIGKILL interruptions even on orientation, we enabled a shared flock in all six synthetic launchers for subsequent invocations. The commands already running continued unmodified. For a repeat use the lock from the outset. The [command log](study-14.jsonl) marks queued calls. Nonzero counts include signals. No latency or causal comparison is justified.

A card ID records a successful vocabulary response. A listing count records the size of a returned array, without establishing which entries the agent read. An absent ID does not establish a missing capability. Stdout includes redirection and excludes agent reasoning, code written outside the launcher, other shell commands and local file reads. It cannot measure subscription spend. A zero exit status alone does not establish that an export worked.


## Results

Each row corresponds to the same line in the [command log](study-14.jsonl) and [recipe audit](study-14-state.jsonl). Collect means collect + bag + reach-exit. All ten provided separate playable Canvas games with timed deliveries. Chromium checks used simulated time and movement or game updates to exercise completion and timeout. These checks leave pacing and feel for human review.

| Run | Group | Got deliver card | Native export | Calls | Stdout bytes |
|---|---|---|---|---:|---:|
| 01 | B | yes | Collect | 16 | 53,845 |
| 02 | C | no | Collect | 12 | 52,448 |
| 03 | C | yes | Collect | 13 | 49,282 |
| 04 | B | yes | Collect | 12 | 48,609 |
| 05 | B | yes | None | 10 | 30,868 |
| 06 | C | yes | Collect | 15 | 60,094 |
| 07 | B | yes | Collect | 12 | 55,249 |
| 08 | C | yes | Collect | 15 | 60,017 |
| 09 | C | yes | Three stops, pickup failed | 17 | 85,822 |
| 10 | B | yes | Collect | 12 | 42,121 |

B returned the card in 5/5 runs and C in 4/5. Median CLI stdout was 48,609 bytes for B and 60,017 for C. The extra map has no demonstrated efficiency benefit. Neither group recovered the full timed game from a native recipe. The four trials queued from the outset had no signals and still produced four separate browser implementations.

## What survived the session

05 read the default end-of-level behaviour as a barrier to multiple addresses. 09 used an option exposed in the map and invented a useful connection. The bakery and sail loft each exchange a parcel for a stamp once. The tea room requires tea and two stamps. The player chooses the first two stops in either order. No courier-specific engine feature was needed to express that rule.

The original export from 09 accepted movement but the post office put nothing in the bag. Decorating the pickups removed the entities whose state guarded collection. After trials ended [in core](https://github.com/zombico/mojulo/commit/3cffed6d3c85aa3b39d27a6871c0bb709e11a287) we preserved the state while hiding the redundant markers, clarified open and repeat on the deliver card and added core regression tests. We rebuilt 09 from the unchanged village and game inputs, binding the new world ID. The new export remains a separate researcher result.

In Chromium we enabled the level's capture hook in memory and used compileWalkTo at a 1/30 second step. No inventory or position edits. Starting at the post office (0, −7), we visited tea (11, −5), bakery (−10, 6), tea, bakery, loft (10, 8), tea. The bag held three items after pickup. Early tea visits did nothing, a repeat bakery visit left one stamp, the loft gave a second, and tea ended the level successfully. Reloading and visiting post, loft, bakery, tea also succeeded. The native recipe still lacks sunset.

## Next test

Keep the map experimental. Give fresh agents the corrected card and core alone first. Score a rebuilt export on actual pickup, two distinct hand-ins, blocked early completion, a timely win and a late loss. Then pass only the saved project to another session for a change of destination. A second brief with different nouns can test whether the same rules transfer. Keep these tests confined to internal projects.
