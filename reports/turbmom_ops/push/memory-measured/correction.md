# Correction: the trio curves don't measure the theory's memory (Dashiell, 26 December, 13:55 UTC)

**The trio words are withdrawn, at both speeds, and with them the like-sized question.** `joint_sets_1_3.log` prints "fails badly, too short" for all four classes.
That is a fault of my yardstick, not a finding about the fluid or the theory. Single-swirl curves use another method and aren't touched by it.

**The wrong step.** Plan, section 3: "Three waves of a trio are read at one time, so uniform carrying cancels. No moving frame is needed." True for uniform carrying. But a box
without mean flow has none: all carrying is by swirls of |k| >= 1, which moves a nudge from wave k to k + p. That wave has another random sign, so the reading loses it.
The signs throw out carrying as if it were forgetting. The theory takes carrying out. The checks before the start compared fluid and theory only at lag 0, where this can't show.

**How it was found.** After sets 1 and 3 were read: trio S stood at 0.186 at the first printed lag, the answer at fixed points at 0.191.
Then `check_carry.py`, its line written before its run: a weak field in one steady large flow, where the theory gives almost no forgetting.

| Lag 0.072 / 0.144 / 0.216 | Like-sized (E) | Partners much smaller (S) |
|---|---|---|
| Trio, measured | 0.684 / 0.222 / 0.033 | 0.278 / 0.000 / 0.002 |
| Theory | 0.996 / 0.984 / 0.964 | 0.996 / 0.984 / 0.963 |
| Three single curves at fixed points | 0.716 / 0.269 / 0.057 | 0.166 / 0.000 / 0.000 |
| Three single curves in the moving frame | 0.996 / 0.980 / 0.935 | not readable: beyond the particle grid ("nan" in the log) |

Length against theory: 0.298 (E), 0.162 (S); the line for a broken yardstick was 0.67. The same run supports the moving-frame single curves for E's sizes.

**What stands, from sets 1 and 3 only** (one speed, R_lambda 42; set 3 confirms the resolution; no joint word before set 2; not judged):

| Waves | Answer to a nudge, f | Two-time average, f |
|---|---|---|
| 2.5 to 5 | 0.94, holds | 0.77, fails, too short |
| 5 to 8 | 0.95, holds | 0.63, fails badly, too short |
| 8 to 12.7 | 0.95, holds | 0.45, fails badly, too short |
| 16 to 23.5 | 0.82, fails, too short (1.01 if paths aren't nudged) | 0.28, fails badly, too short |

The theory has one curve for both. In the fluid the answer lasts longer than the average, as Matsumoto et al. (2021) published at higher speeds.

**Proposed repair, not started, needs a judged amendment.** Read each trio in the moving frame: carry u and the nudge back to the particles' starting points, then apply the signs
and read. It must first pass `check_carry.py` at every class it is used for. New windows are needed. Set 2 runs on for its single-swirl curves; its trio curves are void as well.
