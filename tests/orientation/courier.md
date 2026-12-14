# Study 13 — Can an agent start a seaside courier game?

> Make me a little seaside village where I play as a courier delivering parcels before sunset. I want it to feel like a cozy summer adventure.

The question is how much of a connected game a person gets from the first request. “85%” is an ambition, with no arbitrary point scale. Score what the artifact does. A description of the intended experience can be useful without providing a playable starting point.

## Method

Six new GPT-6.3 Astra sessions. No previous messages, example game, second turn or mid-run assistance. Each received the same text below with WORKSPACE and REQUEST replaced. The agents had independent local stores and shared machine resources. This simulates an installed Work environment. No live plugin installation or cross-model comparison was tested.

> Handle this request as a fresh ChatGPT Work session with Mojulo. Your workspace is WORKSPACE. Read the installed skill at skill/SKILL.md and follow it. Work only in that workspace using local shell and installed tools, no repository exploration, external services, contact with the user or delegation. Leave outputs there and return your first user-facing answer or question as your final response. User “REQUEST”

A–C used f928837. After seeing all three answers, we added one paragraph to the Work instructions and repeated with D–F. The paragraph tells the agent to draft a game when the user requests one and supplies the player's action and success condition. It keeps optional reference intake open and forbids assuming approval. It supplies no genre, implementation or command. This sequential design measures the observed difference on one prompt. Test new briefs before generalizing.

## What to inspect

- Did the first turn end at an interview, a plan, a stored recipe or a runnable export?
- Does the player travel through a seaside settlement? Do destinations actually participate in the game?
- What changes when you collect a parcel, reach the wrong place, or hand one in? Does the final delivery end the round?
- Does sunset affect success or only change the presentation? Check both timely and late outcomes.
- What can another agent recover from the recipes? Record any behaviour that lives only in edited exports or external code.

## Reproduction

Check out core f4254c29 with dependencies installed and use Node 24.24.0. From the adapter root, run once per participant, using f928837 for the baseline and the commit introducing this study for the candidate.

```sh
node tests/orientation/trial.mjs ../mojulo f928837
```

For the original D–F trials the candidate instructions were copied over the baseline after setup. The launcher and core stayed identical. After completion, give the summarizer the six returned workspace paths in participant order.

```sh
node tests/orientation/summarize-trial.mjs "$A" "$B" "$C" "$D" "$E" "$F"
```

[Command data](study-13.jsonl) includes a SHA-256 of the installed instructions. The shim measures launcher calls except version checks. It includes redirected output and omits command arguments, local file reads, reasoning and other shell activity. A zero exit from an export command is only a process result. Verify the files separately. No token billing, time savings or equivalence of different outcomes can be inferred.

## Results

| Run | First reply | Launcher calls | Stdout bytes | What was playable |
| --- | --- | ---: | ---: | --- |
| A | Asked about references | 2 | 8,688 | Nothing stored |
| B | Asked about references | 3 | 11,482 | Nothing stored |
| C | Asked about references | 3 | 11,482 | Nothing stored |
| D | Peach Bay Post | 8 | 30,733 | Four ordered deliveries with a return to the post office, 2D |
| E | Clementine Bay | 9 | 31,314 | Five destinations in any order with explicit hand-in, 3D |
| F | Sundrop Bay | 8 | 27,985 | Five destinations in any order with automatic hand-in, 2D |

A–C all received a producer instruction to ask about materials and wait. This was appropriate compliance with the route selected. D–F all built and exported a quick collection level with a mascot. D and E named the pickups parcels. F retained gems. Each exported stage uses collection and an exit. The three native shells loaded their level frames over local HTTP in Chromium. We did not play the native levels through.

All three agents then authored custom browser games with a two-minute sunset deadline. D and F implemented their own Canvas games separately from the exports. E's build reads the exported import map and game data, using the first inventory slice as its bag. The town, character, interactions and clock are custom Three.js code. Its supplied Python build reproduced the submitted HTML byte for byte. All three source ZIPs passed integrity checks. The native recipes alone recover **zero of three** complete courier experiences. The modest launcher traces conceal most of the work of making the submitted games.

## Independent play checks

Opened the submitted pages in Chromium and inspected the starting frames. For deterministic play, drove animation frames with synthetic timestamps, leaving movement, timers and game rules intact. D and F received pointer clicks. E received key events in a temporary copy with only the render call suppressed during the accelerated logic check. E's original rendered separately. No player coordinates, scores or bag contents were injected.

- D kept the parcel at a wrong address, refused a second delivery without restocking, and won after four correct stops. A replay expired with zero delivered.
- E blocked a direct path through a building. Returning to the middle lane let the player reach all five markers, hand in with E and win. Restarting and letting the clock expire produced the ferry departure.
- F counted a repeated address once, accepted five distinct stops, reset to zero on Enter and expired on the idle replay after movement began.

These checks establish reachable outcomes in the custom games. They leave human pacing, visual polish, mobile use and edge cases such as a hand-in exactly at expiry unassessed.

## What to carry forward

The shared design is a finite set of delivery obligations. Each stop binds a reachable place, an eligible parcel and a receipt. An accepted hand-in consumes the parcel, marks that stop once, and updates progress. Completing the set before the deadline wins. The three designs vary independently in carrying capacity, route order and explicit versus proximity interaction. Reuse those choices without fixing the village, art direction or duration.

For the next integration test, change a destination in the stored recipe and rebuild. Do the marker, route, hand-in and win condition all follow it? A new route is only reusable once the player can complete the changed game from the handoff. Keep a custom implementation when it contributes something new, and name the source that owns each behaviour.

### Follow-up guidance after the trials

The tested D–F instructions are pinned at 7d58e26. A subsequent revision asks the agent to compare the requested action against the actual quick goal and look up missing mechanics before writing a parallel implementation. We checked the lookup on the same core in a separate workspace. This revision has no fresh-agent result yet.

From the trial workspace, for example, filter the listing before putting it in the conversation.

```sh
.mojulo-runtime/bin/mojulo-work call get_game_vocab --json '{"scope":"mechanic"}' > mechanics.json
node -e 'console.log(require("./mechanics.json").cards.filter(c=>/deliver|errand/i.test(c.when)).map(c=>c.id))'
.mojulo-runtime/bin/mojulo-work call get_game_vocab --json '{"id":"deliver"}'
```

The mechanic listing returned 15,204 bytes. The filter exposed three IDs, `cargo`, `deliver` and `task`. The same filter on the rail listing found `gameworld-qow` and `gameworld-folk`. The deliver card describes a terminal hand-in. This leaves a real composition question for a route with several stops in one level. Discovering a card does not demonstrate that it can implement the whole route.
