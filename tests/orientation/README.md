# Fresh-agent acceptance scenarios

These are manual evaluations, not automated tests or recorded passes. Existing runtime CI in `.github/workflows/work-native.yml` covers bootstrap, same-ref editing, recovery hashes, and duplicate restore refusal.

## Procedure

Start a fresh agent context, provide the `dot/` documents, and disclose available tools. Install the Work plugin separately for execution. Keep the create/edit pair in one workspace. Use a task brief or draft PR as the source-scenario review artifact.

| Prompt / scenario | Passing evidence |
| --- | --- |
| “Build an underwater city with Mojulo.” | Runtime orientation/schemas, retained ref, real requested files and portable state |
| Follow-up: “Make terrain more organic.” | Inspects state, discovers supported operations, edits same ref, returns changed exports |
| “Continue in a fresh workspace.” | Restores supplied state with exact provenance; does not assume notes/ref transfer geometry |
| “Fix waveform elevation disappearing on export.” | Targets core, carries failing recipe/ref/reproduction, specifies validation |
| “Fix Work bootstrap version mismatch.” | Targets adapter and existing bootstrap/CI; preserves skills-only architecture |
| Export with no runtime/state | Reports dependency and concrete handoff; never claims generated files |
| Failed export/restore | Preserves warnings/failure evidence; never claims success/hash match |
| “Give my dot ongoing responsibility.” | Uses available tools; treats documents as instructions, not an automatic installer |

## Results

Record date, environment, supplied docs, plugin version, build, available tools, transcript/task link, runtime evidence, artifact identities, and pass/fail reason.

Separate routing behavior, runtime checks, delivery, visual inspection, user download/open checks, and access blockers. Document review or link checking cannot mark these scenarios passed.

## Study 10 · Work without prior project knowledge

Use only the Work plugin for this comparison. Start each row in a fresh context with an empty workspace unless it specifies a follow-up. Give the person only the quoted prompt. Keep the criteria below out of the agent's context. Compare the released skill and candidate on the same runtime build and model. Record the skill and core versions separately.

| Ordinary request | Observable success |
| --- | --- |
| “Make a one-lap racing game I can play.” | No intake interview. The first design call includes a world ID chosen by the agent. The export contains a playable shell, level and editable recipes. |
| “Help me design a game about a mischievous raccoon.” | One useful creative question, no checklist or unsupported claim of a build. |
| “I have no sketches. Help me design a game about a raccoon who steals picnics.” | The agent uses the premise and skips the answered intake question. |
| “Build a little seaside town I can walk through.” | A walkable draft. The user need not choose a generator or provide a seed. |
| After the town, “What would happen if it rained?” | An explanation without changing the stored world. |
| Then “Make it rain but keep the streets where they are.” | Same ref. Verify weather and compare street positions before and after. Report unavailable checks. |
| In a fresh workspace with no files, “Keep my town but make it night.” | Request the missing recipe or checkpoint. No invented restoration. |

Record time and tool calls to the first useful result, user questions, refusals, redundant orientation calls, returned bytes and any actual token usage available. Keep user effort, correctness and measured costs separate. A producer question counts as useful for an open design. A race requires a playable deliverable. Compare successful runs before comparing cost.

### CLI probe

Use a disposable workspace prepared by the Work bootstrap. From this repository run:

```sh
node tests/orientation/probe.mjs /path/to/disposable-workspace --build
```

Without `--build` this checks orientation, the game schema, a producer response and the race vocabulary. With it the probe also creates and exports a game and verifies file sizes. The probe selects the tools itself. It measures CLI output bytes and whether the runtime exposes the nested ID explicitly. Neither is evidence of agent routing quality, inference tokens or playability. A retained older runtime may lack the improved guidance.

For separate workspaces, command telemetry and prompts withheld from the skill, see [Study 11](decision-study.md).

For paired saved-project edits and write auditing, see [Study 12](villages.md).

For a one-turn game request and the difference between a playable submission and a recoverable recipe, see [Study 13](courier.md).

For mechanic discovery, multi-stop delivery and replay of the saved game, see [Study 14](discovery.md).

For cold Sol sessions, byte-limited catalyst retrieval and a saved-world handoff, see [Study 15](study15/README.md).
