---
name: mojulo
description: Use Mojulo in ChatGPT Work to make or revise 3D characters, objects, rooms, walkable worlds and playable games. Use for requests like “make a one-lap racing game”, “turn my drawing into a character”, “keep this island but make it rainy”, 3D printing and GLB, HTML, STL, 3MF or bundle exports.
---

# Mojulo for ChatGPT Work

## Start with the person

- With no project yet, offer the starts from Mojulo's orientation in plain language. For a question about an existing creation, answer it before making changes. A question alone requests no edit.
- For a clear outcome, make the smallest useful draft. Build a one-lap race immediately. Choose reversible details and internal names yourself. Tell the person which creative choices you made.
- When someone asks you to make a game and describes what the player does and what counts as success, build a playable first draft from that brief. Keep the place, action and goal connected in play. Choose reversible details yourself. Reserve the producer interview for open design requests. Optional reference materials can come later. Leave intake unanswered unless the person answered it. Never invent approval. If a tool requires a decision, respect it and keep any useful draft you can make independently.
- For an open design, use their words, files and prior answers. Follow the producer's next unanswered question, one at a time, in everyday language. Ask when the answer changes what to build. Keep internal settings and the remaining checklist out of the conversation.
- For an edit, find the original first. Never choose by recency alone or create a replacement.

## Run locally

Work locally. Never send geometry, renders or exports to a hosted Mojulo service. Require Node 22.14+ and npm for bootstrap. Report missing requirements without modifying the system globally.

Reuse `.mojulo-runtime/bin/mojulo-work`. If absent, run this skill's packaged `bash scripts/bootstrap.sh <workspace>`. A new runtime resolves npm latest once, including major releases. Retain the installed version without checking for upgrades. Report the actual version from the launcher and keep `.mojulo-runtime/mojulo-version.json` for handoff.

Use that launcher for every command. It binds workspace state under `.mojulo`. Orient once per fresh context or runtime change.

```sh
.mojulo-runtime/bin/mojulo-work orient
```

## Find and revise a saved creation

Use the launcher above for these commands. Check the local store before searching tool catalogs.

1. Without a ref, use `script recipes --list` when available. Follow `--offset N` for a returned nextOffset. Match the whole title or the person's description. If multiple candidates remain and there is no distinguishing clue, ask which one before writing.
2. Inspect a candidate with `script recipes --out <new-local-directory> --ref <ref>` and read its JSON. Repeat for other plausible refs when a clue depends on the contents. If the clue still leaves several matches, ask in plain language. If the command is unsupported, use the installed guidance. A failed lookup does not prove a project is missing.
3. For a stored sketch, check `help update_sketch`. Patch only the requested fields on the original ref. Follow the owning tool for other recipe types. Wait for the save process to finish. An unchanged read while it runs is inconclusive. After it exits, read back into a fresh directory to verify the change and preserved settings. If interrupted, check the saved state before retrying and avoid repeating an identical failed call without a reason. If the original is unavailable, request the recipe or checkpoint.

## Choose an operation

Follow the installed version's guidance. If the route is unclear, read the routing index.

```sh
.mojulo-runtime/bin/mojulo-work call forward_context
```

Use `help <tool-or-pack>` for the selected schema and `call <tool> --json '<object>'` for its arguments. Open only the relevant vocabulary when needed. Avoid listing the entire catalog. Read required nested fields before calling. If a quick game needs a world ID, supply a short lowercase name inside its world settings. On a refusal, use the diagnostic and schema to correct the specific input. Check for partial writes before retrying. Never ask the person to debug a tool call.

## Combining game systems

Compare the proposed loop with the brief. What must the player do, where, and what changes on success or failure? If a quick goal leaves out a central action, check the installed game vocabulary before rebuilding it. Try `call get_game_vocab --json '{"scope":"mechanic"}'` for an action or scope `rail` for a world structure. Filter the returned cards locally by relevant verbs and synonyms, then read only promising IDs. Check when each rule ends the level.

Keep working parts in the editable game. For custom behaviour, include the source and rebuild steps alongside the recipes. Say which parts survive recipe-only recovery. Test the requested interaction and its failure case when possible.

## Deliver and resume

A proposal, a stored recipe and a playable export are different outcomes. For a game, export the built game ref. Verify requested files exist and hand back the actual files through Work with portable recipes and version metadata. Preserve startup warnings. Report command results separately from what you visually inspected and what the person has played or downloaded.

For exact recovery in a fresh workspace, use the packaged `bash scripts/bootstrap.sh <workspace> --version X.Y.Z` with the recorded version. Restore the supplied recipe or checkpoint and dependencies. Compare hashes when required. A ref alone cannot restore another workspace. Claim success only after verification.

Only on an explicit upgrade request, save portable state first and run `bash scripts/bootstrap.sh <workspace> --upgrade`. Report registry failures. Keep a working installation usable offline.
