# Four sessions, four principles of our own (owner's request, 2026-12-25)

**The question.** What sets the time for which a swirl keeps the motion it was given, and which one principle gives that time in every flow: near a wall, far from one, in uniform shear, in jets, wakes and mixing layers, with rotation?
A principle here is one physical claim in words, and equations that follow from it with **no fitted or tuned number**, "universal" constants included. The goal and the rules are in `AGENTS.md`.

| Session | Starts from | Branch |
|---|---|---|
| **Anselm** | statistical mechanics: what is conserved, what an average can never do (turn negative), what a sum of many small kicks must look like | `claude/memory-principle-anselm` |
| **Birgit** | vortices in space: stretching, tilting, pressure, one vortex tearing another | `claude/memory-principle-birgit` |
| **Cosima** | information: how much the past still tells about the present, and what destroys that knowledge | `claude/memory-principle-cosima` |
| **Dragan** | symmetry and geometry: what every observer, moving or turning, must agree on; what a wall, a size and a neighbour can and can't know | `claude/memory-principle-dragan` |

The start is a start, not a fence. Anselm and Cosima run on the larger of the two current models, since a closed equation from one claim is the hardest step here; Birgit and Dragan on the other.

## Steps
1. **Your own idea first.** Before opening any page of `ideas/`, `judge/`, `requirements.md` or the ledger, write the core: the claim in words, why it should hold, what it says about memory near a wall, in uniform shear, in a free layer and under rotation.
   Two or three cores if you have them. Commit and push as `ideas/round_3/<name>/core.md`. It is never edited afterwards.
2. **Then read what exists:** `ideas/v2_order_of_work.md`, `v2_requirements.md`, `v2_equation_8.md`, `v2_nothing_to_give.md`, `v2_memory_across_flows.md`, and what those point to. Say plainly if your core is already there or already published; then change it or add what is new.
3. **Equations.** At least two different forms of the core. Per form: exact steps, assumptions and choices listed apart; the count of each; every number and where it comes from. State: does it conserve energy, can an average turn negative, does uniform
   carrying change anything, does turning act, what happens at a wall and when viscosity alone acts.
4. **Predictions before numbers.** Write down what the form must give and what would count against it, push, then compute. Box turbulence without mean flow comes first, then weak uniform shear. Paper checks of about a minute; no simulation, no long job, no solve of a benchmark flow.
5. **Card.** `ideas/round_3/<name>/card.md`, at most 150 lines: core, forms, results good and bad, weakest point, one surprising prediction. Then stop and tell the coordinator in at most 120 words.

## Limits
- You never declare your idea dead or true. You may park it and say what is missing. Another agent tests it, a judge rules.
- No number is chosen because it gives the right answer. If several versions are possible, list them all with their results.
- Data open for choosing: plain channel and pipe, boundary layer, decaying box turbulence, uniform shear without rotation, round wake. **Closed:** `data/homogeneous_shear_stationary`, `data/channel_injection_suction`, all scores files, `run*/`, `b1d/distance.md`,
  anything sealed. Jets, plane wakes, mixing layers, Couette, rotating, curved and rough flows may not choose or adjust anything: say what your form predicts there, don't open their data.
- Push at least every 30 minutes, to your own branch only, `[skip ci]` in the title. Start no sessions of your own. At most one helper agent at a time.
- Messages: only success, failure, a surprise or a needed decision. Progress goes into the branch.

## Cards in (unjudged; for testing by somebody who grew none of them)
| Card | Core | Box turbulence, measured 1.5 to 1.7 | Stops at |
|---|---|---|---|
| Birgit, `claude/memory-principle-birgit` e5ea2e9 | the strain of larger swirls grows a wave inside a swirl, which breaks it | 1.03 to 1.77 over eight variants | how large the wave is at the start |
| Dragan, `claude/memory-principle-dragan` 6ee24be | memory lasts as long as the swirl's size does; rival: only lasting stretch erases | 1.32 to 1.41 (first), 1.53 to 1.73 (rival); up to 1.04 to 1.92 with the cut moved | what counts as "larger than itself" |
| Cosima, `claude/memory-principle-cosima` 2185f4f7 | a swirl forgets only through what couldn't be predicted | 0.68 and 0.73; the one-rate form has no finite value | a trio gets out of step more than ten times sooner than its members become unpredictable; parked by its author |
| Anselm, `claude/memory-principle-anselm` 7f0adda4 | memory belongs to the relation of three; a kick they share doesn't wear it | 1.39, 1.53, 2.21 for three ways of closing; no number claimed | the life of a kick belongs to a relation of four, that of four to one of five; and kicks that stretch give no answer. Independence of the core unproven (hook blocked the first push) |

**Seen in both, by reading only:** the clock is the strain of the swirls larger than itself, and the answer hangs on where "larger" begins. No number inside the measured range is support for either: other choices of the same idea fall outside.
