# The test kit: design (Alruna, 29 December 2026)
Written and pushed **before any check was run.** A line below is not moved afterwards to make the proof come out; a change is added at the end with its reason.

## The door
A form is one function `form(net, ask)`. Real modes, `du = L u dt + A(u,u) dt + white stirring`, `<du du^T> = Q dt`.
- `net`: `L`, couplings `A[a,j,k]` (symmetric in j,k), `Q`, start `R0` (Gaussian). A given ride is in the net as ordinary modes that nothing pushes and nothing damps. Flows and wave nets also carry their geometry (`geo`), for a form that reads paths.
- `ask`: settled, or a march to given times; resolution 1 or 2.
- Answer: `R = <uu>`, the energy each trio hands each of its legs, and one of `ok`, `none` (no answer), `cannot` (the form isn't defined on this net).

The exact answer goes through the same door. A trio is a triple of modes with a coupling; every net prints trios found against trios it has.

## The checks, in order; the kit stops at the first failure
Energies "negative": the least eigenvalue of R below -.001 of the largest, at both resolutions (round four, rival 10's lines).

| # | What is run | Fail | Pass | Line from |
|---|---|---|---|---|
| 1a | fed (unstirred) swirls at leading order: nets of six with one unstirred swirl; a net of four real waves with two unstirred | energy handed over off by > 1% of its size, or `none` | ≤ .1% | rival 10, 3a (.1%); 1% is its control line |
| 1b | first correction beyond pairs, settled: three nets of six with a trio that has no push of its own, two nets of eight with a lopsided L | coefficient of c³ off by > 1% of its size, or `none` | ≤ .1% | rivals 9 and 10, check 1: controls "must fail" above 1%; their recorded faults are 5 to 65% |
| 2 | 100 new nets of six marched to t = 12, spreads ln 1 and ln 1.5; half free (no loss, no stirring), half with losses and three unstirred swirls. Then 40 nets with three unstirred, settled, exchange followed up to 2. Two steps | a negative energy, or a march that runs off, in any net | none in any net | round four, "strong exchange on tiny nets"; its judge's settled nets |
| 3a | slaved swirl: loss 5, 25, 125 against pushers' .1, c = .1 sqrt(loss), three nets | its energy off the draws by > 5%, or `none` | ≤ 5% in all nine | rival 9, check 3b |
| 3b | lasting pushers: loss 1, 10, 100 | off the exact value by > 1% | ≤ 1% | rival 10, 3c (form exact to 1e-8; 1% allows a marched form) |
| 4a | uniform ride, V² = 1 and 16 times the energy, whole, in 2 and 3 parts, on four real waves | R moves by > 1% | ≤ 1% | round three: "moves the stress by more than 1%" |
| 4b | slow ride of finite size (wave d = a quarter of the swirls' waves, with sidebands). Read: size of the exchange's effect with the ride over without it, form against draws | the two ratios differ by > 15% | ≤ 5% | **no line or recorded fault exists;** wide on purpose, between is "can't tell" |
| 5 | equal energies (nets of six); energy trio by trio; each settled answer balances energy mode by mode | > 1e-8 of the size; balance > 1e-4 | below | rival 10, 4a |
| 6 | size 4 sheared flow, cells S, U, U unstirred, ride 0, 1, 4 | a negative energy, or stress moves > 1% with the ride, or stress miss above the pairs' (ratios 1.083, 1.116, 1.114) in two of three cells, `none` counting as a miss | none of these | round three, as printed |

"Can't tell": between the two lines; the two resolutions differ by more than the distance to the nearer line; or the form answers `cannot` on every net of a part. A check passes only if each of its parts does. "Can't tell" doesn't stop the kit, and the final line lists it.

## How often a sound form fails by chance; what slips through
| # | A sound form fails by chance | A fault that would be missed |
|---|---|---|
| 1 | not by chance (no random numbers); only if its own solver is worse than the line | under 1% of the first correction; anything beyond that order |
| 2 | never: the exact flow's energies are squares | a form that goes negative in fewer than about 3 nets in 100 (at 95%); exchange stronger than tried; large nets |
| 3 | 3a: draws' error .2 to 1% against a 5% line, so under 1 in 1000 | under 5% on a slaved swirl |
| 4 | 4a: not by chance; 4b: draws' error, to be measured and stated | under 1% (4a); under 15% (4b) |
| 5 | rounding only | a form that keeps energy and is wrong |
| 6 | draws aren't involved in the form's side; the stored exact stress has its own error, under .5% | anything that happens only with more waves or at walls |

**What no check sees:** wrong lifetimes that only show beyond the first correction and don't go negative. Passing isn't evidence that a form is right.

## The proof: expected before any run
| Form | Program reused | First failure expected |
|---|---|---|
| exact | moments (`foursomes/programs/lib`, `rival-two-accounts/exact`), draws | none |
| pairs | `real-waves/judge_programs/p` sums on one block; on the flow `many-waves/run/pairs`, `pairs-ride-tests/ride` | 1b (no neighbours' push). The record's fault is under a ride, so **4a is also run alone and must fail** |
| rival 7 | `rival-displacement/rd` | 1a |
| rival 10 = Q0 | `rival-two-accounts/acc` | 2 |
| form Q | `rival-whole-trio/q` | 3a |
| form B | `foursomes/programs/lib` | 1b |

## Seeds
Net seeds are `71000 + offset + k`; draws' seeds follow them. A judge's second set is `--offset N`, chosen by the judge and not by me.

## Added after the first runs (no line was moved)
- The committed pair program can't start from a swirl with no energy: the plug starts unstirred waves small. The settled answer doesn't depend on it.
- Rival 10's plug first had only its simple repetition, and it "failed" 3a with no answer. Its page had replaced that solver (`c3b2`); the plug now falls back to it.
- Check 4: the exact rides are averaged over 100 000 copies (4a) and 30 000 (4b), then stored.
- Check 6: the exact ride draws are six times as long as first set (six pieces of 20 000 a seed set, fixed before the long run), because one piece left the draws' own error as large as the 1% line.
- Numbers in checks: 1a at exchange .02 and .01; 1b at .0003, .05 and .1, the small one giving the form's own leading order.

## Additions asked by the coordinator (29 December), written and pushed before any of them was run
No line above moves. Sources on `claude/upbeat-ptolemy-prz23u` at 28d49c8: `push/edge-of-the-possible/`, `judge/push_birth_by_birth_derivation.md`.

| # | What is run | Fail | A sound form fails by chance | Would miss |
|---|---|---|---|---|
| 1z, **before 1a** | one trio, coupling (-.3, 1.3, -1) times 1, .3, .1, .03; losses (5,1,1), stirring (0,6,2); march from strangers to t = 10, two steps; settled where the form has only that | an energy below -.001 of the largest at both steps, a run-off, or `none`. No closeness line (1a, 1b carry that) | never for negative energies | a fault that shows only after t = 10 or with other losses |
| 2, the table | wherever a form supplies pairs, trios and foursomes: the table of all averages up to four, scaled so strangers give 1 in each direction (Ada's `edge`), at every listed time and at settled answers. Energy line unchanged | lowest direction below -.001 at both steps, first crossing times alike as for energies | never: a real flow's table is a matrix of squares | no foursomes, no table: printed `not supplied`, and it changes no verdict |
| 3c | one slaved swirl fed by 5 separate pairs of lasting pushers, loss 1, 10, 100; exact 5 times 3b's | energy off by > 1% (3b's line) | not by chance | under 1% |

**Must fail, added:** form C (`birth-by-birth`, the judge's `loss.py`) at **1z**; the hand-made "a swirl's drain answers its present strength, the others' mean push" form at **3c** (it gives 5 times too much by its page's hand calculation; it has no program, so its plug is that formula on that net and `cannot` elsewhere: it tests the check, not the form).

**Beside closeness figures**, where a guess says anything: the miss of "all energies equal" (the exact total shared equally) and of pairs. No line uses them.

## After the judge's gate (29 December: `judge/push_test_kit_gate.md`, cleared with conditions)
No line's number moved. What a crossed line may do, and two rules of the table, now written:

| May stop the form as plugged in | May only warn |
|---|---|
| a negative energy or run-off at 1z or 2; 1a; 1b; 3b, 3c off by > 1% (not for a form that rests on energy balance: their couplings don't keep energy); 4a (form without random numbers); 5 | the table of averages; "no answer", until someone else's solver agrees; 3a's 5% (its margin is thinner than stated: one stored value is 1.9% above finer draws); 4b; 6, which is closed until the exact answer passes it |

- `warn` is its own word: the kit goes on. No check passes while a net is unanswered.
- **The table's cut and -9:** the table is scaled by the pair averages; a direction of those with energy at or below 1e-12 of the largest (but not below -.001 of it) has no scale and is left out; where an energy is below -.001 of the largest, the energy line itself, the table is recorded as -9.
- The helper `door.settle_given_R` dropped averages that only the exchange makes, twice over: pair averages neither L nor Q links, and trio averages among modes with no coupling of their own. Mended; rival 10 at 1a on the wave net through it: off by 7e-6.
- A fail counts once somebody other than the form's author has rerun it; 1b also with `--smaller`.
- Rival 7's plug reports its run-off (negative energies on the way) as that, not as "no answer".
- Check 6: the exact answer passed it on the six-piece draws (4:11 UTC, `logs/proof_exact_check6.log.txt`). It stays warn-only.

## After the second gate (29 December: `judge/push_test_kit_gate_2.md`, cleared with conditions)
No line moved.
- `door.settle_given_R` takes the whole array of trio averages and refuses anything else.
- A run-off is a fail only at both steps (1b, 3b, 3c as elsewhere); at one step it is "can't tell".
- Every "can't tell" is listed, also beside a warn, and the last line says whether check 6 was run. Check 6 stays warn-only, on request.
- Mocks that must trip these: `mocks.py.txt` (`bash run.sh.txt mocks`, `logs/mocks.log.txt`).
