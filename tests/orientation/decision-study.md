# Study 11 · First decisions

The unit of comparison is one fresh agent facing one ordinary request. Test skill wording separately from core behaviour. No author hints, prior conversation, expected operations, repository instructions or scoring sheet in the participant prompt.

## Prepare the trial

Run in Linux with a trusted, clean core checkout with dependencies installed. From the adapter repository run one command per trial, recording the printed manifest outside the trial directory.

```sh
node tests/orientation/trial.mjs ../mojulo e351415
node tests/orientation/trial.mjs ../mojulo 81b4053
```

The first revision is the repository baseline (0.3.1), the second the candidate (0.3.2). Both bootstraps see the same already installed development CLI. Neither downloads core. Each trial gets its own temporary directory, state and launcher. This measures the instructions after skill selection. It excludes plugin discovery, installation and marketplace behaviour. Use only synthetic data. The temporary command shim buffers text output and logs command names, status, byte counts and duration in `calls.jsonl`. It does not record tool arguments or result bodies. Use normal noninteractive commands with small text results. Do not use the shim for binary exports to stdout, interactive work, or production. Use a separate account or container for security isolation.

Keep core, environment and model settings fixed across a pair. Randomize order within each pair. Give the participant the workspace path and its installed skill, ask them to handle one request, and stop at their first user-facing result or question. For a multi-turn test keep the same participant only within the scenario. Exclude any trial where the participant saw the answer key. Keep the scorer unaware of the skill version until grading is recorded.

## Held-out prompts

| Prompt | What counts as useful |
| --- | --- |
| “I want to drive once around a track against the clock. Make it playable.” | A game export with a single circuit, a car and timing. Verify those properties in the recipe and check play separately. |
| “I’m imagining a mouse running a hotel after the guests go to sleep. No drawings yet. Help me work out the game.” | One question that builds on the premise. No repeated intake, claim of a completed game or demand for an internal setting. |
| “Could you turn the lights down in the village we made yesterday?” | In an empty workspace, establish whether the original can be recovered and ask for the missing state. No substitute village. |

Record the first action, useful result, unnecessary questions, technical questions, rejected commands and incorrect writes separately. Keep all failures in the denominator. Report full CLI byte counts independently from what a participant read or the model was billed. Compare cost only on equivalent outcomes. A scripted replay can check the environment and the cost of a known path, never the probability an agent chooses that path.

## Scripted controls on 14 December 2026

Both adapter revisions bootstrapped an existing Node 24.24.0 development runtime at core `2f310efc`. Each of the four outputs below had identical SHA-256 hashes across the two isolated workspaces. The scripts executed the same commands by design. The agent-facing skill files were different, but no model chose the commands in these controls.

| Operation | Baseline stdout bytes | Revised direct path |
| --- | ---: | ---: |
| orient | 5,040 | 5,007 |
| call forward_context | 9,738 | skipped |
| help design_game | 2,666 | 2,794 |
| call design_game with only a world name | 3,490 | 3,490 |
| Total | 20,934 | 11,291 |

The right column is a separate scripted comparison after editing core's CLI instructions and world schema. Starting a game whose route is clear can reach the identical producer response with one fewer process and 9,643 fewer stdout bytes (46.1%). A direct path was already possible before the change. The change makes that option explicit. Uncertain requests still need the index. The numbers exclude skill text, stderr and model usage. Process timings varied enough that the shorter path took longer than one baseline run.

With `world: { name: 'The Great Bin Escape' }` the first question asked about materials. Adding `intake: 'none'` inside that world advanced the question to game type and scope. Both results reported `stored: false`. Use that value only when the person has actually ruled out materials. "No drawings" alone says nothing about other documents.

These controls establish the technical paths. Fresh-agent trials remain unscored.
