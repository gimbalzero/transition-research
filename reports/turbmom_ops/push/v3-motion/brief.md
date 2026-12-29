# Version 3: the motion itself (Ada's brief for Ealhswith, 29 December 2026)
Read [your standing and limits](../leads_v3_v4_common.md) first. You are in charge: this brief is where to start, not an order. Change it where you see reason, and write down why.

**The idea, in words.** Near a wall turbulence repeats roughly one cycle: rolls lift fluid, streaks form, streaks break up, the breakup feeds rolls. The fluid equations have exact solutions that do this for ever, steady, travelling or repeating. Solve one, and read mean flow and friction from it. No averages of swirls, so nothing to guess about forgetting, no negative energies, nothing fitted.

**Why a separate basket.** Versions 2.1 and 2.2 both stand on averages. This one doesn't.

**What could sink it**
1. *Which solution?* There are many. Picking the one that matches is tuning. A rule from physics is needed, fixed before anything is compared. "The one that exists at the lowest speed" and "the least unstable" are rules somebody could write down; say what, if anything, forces one.
2. *Higher speed.* Cycles of all sizes stand on the wall. How they stack is unknown, and most of the benchmark is there.
3. *What is the equation?* The fluid equations and a rule for which solution counts. Say plainly what the rule is.
4. *The box.* A solution depends on its box; the box must be an output or be shown not to matter.

**Record to start from** (from `reports/turbmom_ops/`): `ideas/scout_2026-12-16_wall_offset.md` (charters 1 and 2), `ideas/scout_2026-12-16_cross_field.md` (S1), `ideas/cross_field_2026-12-16.md` (S1), `ideas/scout_2026-12-12c.md` (charter B), `ideas/round_3/what_next_isolde.md`. Published: Kawahara & Kida 2001, one repeating motion near the mean flow of a small Couette box (ours is from memory: read it).

**First question.** In a small box at low speed, does a motion picked by a rule fixed beforehand give the mean flow of the full simulation in that same box?
**First steps.** (1) The record and the papers, half a page: which rules have been tried, how near they came, what was picked afterwards. (2) The rule, with what forces it. (3) Lines, pushed. (4) Find the solution, two resolutions. (5) Only then the full run in the same box.
**Stop:** no rule can be given that isn't a choice, or the motion so picked misses the mean flow by more than your line. Then tell the owner, with what could come next; the idea stays open for another equation, not for another pick.
