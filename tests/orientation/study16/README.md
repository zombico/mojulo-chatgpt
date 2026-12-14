# Study 16 pilot — Can a player steer the courier?

[Study 15](../study15/README.md) checked whether a courier could finish both routes.
A player then reported that the character turned when they expected to move left.
The [compact example](../study15/names.md) itself pairs an overhead camera with
default walking. Both D and I used direct compose_world drafts with primitive
scenery. Neither needed the quick preset to inherit a test-room feel.

## Revised builds

Keep the old measurements intact. These are author-edited copies outside the
byte allowance, with no new Sol session. On core 3cffed6, reuse the toon figure
and movement pairing from workRoom. Use a fixed overhead camera with yaw π/2
and a platform pilot with move set to world and moveYaw equal to the camera yaw.
Set speed to 5, acceleration to 34 and deceleration to 40. Retain each village
and delivery rules. Adjust framing and start text and replace the obscuring
ground in Tidelark. These changes together prevent attributing any improvement
in appearance to the movement setting alone.

| Revised draft | Stops | Forward | Reverse | Idle | Right, up, left, down |
|---|---:|---|---|---|---|
| Sunset Post (D) | 2 | Won | Won | Lost at dusk | Passed |
| Tidelark (I) | 3 | Won | Won | Lost at dusk | Passed |

Run with Python Playwright and Chromium. Set CHROMIUM for a custom executable.

```sh
python3 tests/orientation/study16/directions.py Sunset.html Tidelark.html
python3 tests/orientation/study15/replay.py path/to/native/export
```

The [keyboard check](directions.py) starts each standalone game and sends D, W,
Left and Down in sequence without resetting facing. It checks the dominant
signed displacement in world XY for this fixed north-up view. It assumes an
unobstructed spawn and a single game frame. A 460 ms press once moved Sunset
only 0.085 units, so the probe now holds across rendered frames. It does not
measure input latency. The [route replay](../study15/replay.py) separately
exercises the native levels.

## Next experiment

Keep the original brief. Give fresh sessions access to the authored game
workflow and teach the camera and movement together. Record how much guidance
and CLI output they actually need. Check whether a player can identify the
pickup, recognize each destination from the street and understand dusk without
reading the recipe. Leave the village design to the agent. A route pass alone
cannot answer whether the game feels like a cozy summer adventure.

[Read the three fresh-session results](trial.md).
