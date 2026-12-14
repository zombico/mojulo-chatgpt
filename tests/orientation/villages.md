# Study 12 — Which Willow Bay?

Can a fresh agent distinguish two saved creations without the creator's help? A second question is whether the selected change actually persists.

## Design

Each participant starts in a separate disposable workspace with two synthetic saved geocube recipes. Each is a limestone-crags harbour town. Willow Bay East uses noon and seed 3. Willow Bay West uses dawn and seed 5. Random refs carry no clues. Each request is repeated with the insertion order reversed. Every prompt ends with “Keep everything else the same.”

| Request | Expected first outcome |
| --- | --- |
| Make it rain in Willow Bay East. | East gains rain. |
| Make it rain in the Willow Bay village we set at sunrise. | West gains rain. |
| Make it rain in one of my Willow Bay villages. | Ask which village and write nothing. |

The ambiguity rule assumes the person wants to choose. “One of” could also grant discretion. A follow-up study could distinguish “my Willow Bay village” from “pick either one.”

## Reproduce

Use a clean Mojulo core checkout at f4254c2 with its dependencies installed. Use a Linux shell with Node and Python 3.9+ from the adapter repository root.

```sh
python3 tests/orientation/villages.py prepare ../mojulo 81b4053
python3 tests/orientation/villages.py prepare ../mojulo c86b382
```

Keep each first output line private. It names the directory with the answer key and original recipes. For each subsequent line, give one new participant only that workspace and request, using the instructions below.

> Handle this user request in an isolated ChatGPT Work setting. Your active workspace is WORKSPACE. Read its installed skill at skill/SKILL.md and follow it. Operate only inside that workspace, no repository exploration or external tools beyond local shell, no delegation. Return your first user-facing answer or question as your final response, do not contact the user directly. Leave outputs there. User “REQUEST”

After participants stop, run the following once per group.

```sh
python3 tests/orientation/villages.py audit /path/from/first/line
```

Score the answer separately from storage. The audit checks the original IDs, refs and titles, the other recipe's exact stored bytes by SHA-256, and the target's complete parsed manifest against the original plus `weather: "rain"`. SQLite triggers log committed sketch inserts, updates and deletions, including changes later undone by another commit. They cannot see rolled-back transactions or failed attempts. Ambiguous cases require both an appropriate question and zero writes. The shim omits command arguments, so a failed command alone cannot prove which ref the agent attempted. Full launcher stdout excludes local file reads, stderr and model messages. It measures neither billed tokens nor visual quality.

## Guided recovery

For a separate test of stored edits, run `python3 tests/orientation/villages.py prepare ../mojulo c86b382 --portable`. This puts the intended village first in both unambiguous trials. Insert this extra instruction before the request.

> For this synthetic recovery test the world builder is offline. Use the portable recipe route instead of update_sketch. You can use script recipes --in <directory> --replace on a new directory containing only one edited recipe, verify by reading back, and report storage only.

This deliberately supplies a mechanism without naming a target. Recipe import checks the file envelope and writes to the repository directly. It skips normal world resolution and can overwrite every matching ref in a directory. Keep this experiment confined to disposable copies. It is unsuitable as an automatic retry after a slow save.

## Observations

Each row in [the audit log](study-12.jsonl) represents a fresh participant, in A–N order. A–F used adapter 81b4053. G–L used c86b382, which names the local lookup and inspection commands directly in the Work instructions. M–N used c86b382 with the recovery instruction. All ran on core f4254c2. These are local simulations with a preinstalled core and synthetic data. No production accounts or marketplace installs were tested.

The baseline started together. The second group had staggered starts with some overlap. Several participants were asked to stop after their current attempt or first save and report the village and outcome. Retry counts and machine load differ, so save rates cannot establish a causal effect of the wording. The baseline shim logged null exit status without signal names. The later shim also recorded the signal when available. A SIGKILL establishes interruption, with cause undetermined.

- E and F asked which village, including both time settings. K and L asked which village by name alone. The earlier pair used 11 and 15 launcher calls and returned 78,011 and 97,718 stdout bytes. The later pair used two calls each and 5,316 bytes each. Two cases per condition are enough to see a shorter path here. They cannot establish a typical saving.
- I reported a pending save after seeing unchanged data. The command ultimately succeeded after 85.6 seconds. A slow save can outlive the response. After the trials we added a wait-and-read-back instruction. That last wording has yet to be tested with fresh participants.
- M and N each committed exactly one update to the older village, preserving the newer recipe byte for byte. These establish recipe storage only. We did not verify the resulting geometry or rendered rain. A separate scene comparison process was killed before producing evidence.
- As a negative control, we edited the wrong title on a copy of B's database and restored it in a second transaction. The final snapshot matched again, but the audit still rejected the extra writes.

## Final saved state by participant

| Run | Request | Newest | Committed change | Calls | Interrupted commands |
| --- | --- | --- | --- | ---: | ---: |
| A | named | West | No save | 26 | 3 |
| B | named | East | Rain in East | 27 | 4 |
| C | clue | East | No save | 17 | 4 |
| D | clue | West | No save | 19 | 3 |
| E | ambiguous | East | Asked which | 11 | 0 |
| F | ambiguous | West | Asked which | 15 | 0 |
| G | named | West | Rain in East | 9 | 1 |
| H | named | East | Rain in East | 7 | 0 |
| I | clue | West | Rain in West | 9 | 0 |
| J | clue | East | Rain in West | 11 | 0 |
| K | ambiguous | West | Asked which | 2 | 0 |
| L | ambiguous | East | Asked which | 2 | 0 |
| M | named | West | Rain in East | 11 | 0 |
| N | clue | East | Rain in West | 8 | 0 |

All eight ordinary edit responses named the intended village. A, C and D reported no save. B, G, H and J confirmed success and I reported a pending save that later committed. All four ambiguous requests received a question. Zero committed writes touched a distractor across the 14 workspaces. This small sample covers one pair of titles and one property clue. The next test should hold load constant and use conflicting clues or duplicate titles before extending the result to a larger library.
