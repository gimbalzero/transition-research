# A swirl moved by a loss and a noise, both with memory (Hallveig, version 10, 30 December 2026)
**Result: NO FORM.** First version (775254dd): **JUDGED UNSOUND as worded;** the check and "no form" stand (Hallbera, [report](../../../judge/push_v10_noise_with_memory_derivation.md), whose wordings bind). This page is rewritten to what holds; what is withdrawn is in section 5. One attempt, spent. One hand, on paper, one small check ([gain.py.txt](gain.py.txt), [log](gain.log.txt)).

**Ada's question.** A real process that isn't copies: each swirl moved by a loss with memory and a noise with memory, both from averages. What must the noise know to carry the loop, and does it stay a possible noise at strong exchange?

**In short**
1. *Such a process always exists, so its existence says nothing.* What the noise must know hangs on how loss and noise are split, and nothing forces the split.
2. *Where the loop sits:* two pushes on one swirl are related when their pushers were fed by the same strangers. That takes sums over partners. It isn't shown to need more than the C and G of single swirls and the couplings.
3. *Possible at any strength:* yes for a square of **undressed** strangers, which isn't a noise read from averages. **With C read from averages it is open:** the shares that keep the square positive are already inside C, and counted once they leave the loop alone, which has no sign.
4. *Energy trio by trio isn't had from such a process by itself:* its noises are independent, so its own average of three swirls is zero. I found no cut of the noise whose balance is also safe, and have no proof that there is none.

## 1. The process
    du_k/dt = - N_k u_k - int_0^t eta_k(t,s) u_k(s) ds + f_k(t),     F_k = <f_k f_k>,     f_k independent from swirl to swirl

Energies are possible for any causal eta and any covariance F. For a settled flow with given C, eta = 0 and F(w) = (w² + N²) C(w) already does it (the judge). So C fixes F only once eta is chosen.

## 2. The loop
Write each pusher as a stranger v plus what strangers fed it. The push on k then has parts with one, two, three and more strangers. The part with one stranger belongs to the loss (where eta holds it), and eta then sends terms back into the part with two; I had left both out, so I have **no complete first correction of the noise.**
The three-stranger part squared holds each push with itself (the energy its pusher was fed) and two different pushes with each other, a piece of the loop. The other piece is a pair handed over from another pair.

## 3. The check
Six swirls, four trios, 400 random nets, exact expansion. Swirl 0 is pushed by 1.2 and 3.4; 1 is fed by 3.5 and 4 by 2.5.
- "On the tiny net with 1 and 4 given as empty, the fourth-order term of the settled series, read at given energies, is negative for an empty swirl 0 in 121 of 400 random nets, pairs being zero there. No settled weak flow has that state."
- With the energy that 1 and 4 are fed, the sum is positive in all 400, as it must be.
- "So a rule whose first correction is that polynomial at all energies, *regular up to the empty swirl,* would take energy from an empty swirl. A scalar, fourth-order instance of the clash in `push/possible-averages`."
- **Without "regular" it is false:** the judge built a rule of present energies that keeps energy trio by trio, has the first correction and never takes from an empty swirl. It is a limiter with a free power: no candidate (rule 11), but it refutes "can't".

## 4. What is left open
- **Counting shares once.** *HINT, after the judge, unjudged, not worked out:* take what each pusher was fed out of the pairs' part and leave it in the square only. The pairs' part stays a covariance as long as each swirl's C minus its fed share is one. Whether that holds at strong exchange, and which eta goes with it, I don't know.
- **The energy balance** for a noise so built. The exact loop already gives a gain that isn't in proportion to a swirl's own energy, so the pairs' safe account doesn't carry over.
- The ride: not worked out.

## 5. Withdrawn
| I had written | Why not |
|---|---|
| A rule of present energies can't meet E6 and E7 | only with "regular", and that is on record |
| The exact first correction takes from an empty swirl | in the flow an empty swirl's trios are zero; it is a series read where no such flow is |
| The square adds a push the equations don't have; somebody must pay and nothing says who | it keeps one exact term and drops its fellows; the bill comes from the cut, and E2 fixes the payer |
| Energies are then no longer safe | the process's energies are safe always; what fails is the energy balance |
| The noise can be possible at any strength (without "undressed") | section "In short", 3 |
| The noise must know more than single swirls hold | the page's own formula used only C, G and couplings |
| In a march the trouble doesn't arise | nothing was marched |

## 6. The record, prior art, choices
- *Not one of the four:* `rival-square` squares a one-time probability, `rival-process` uses white signs, form P reads the force from the exact law, form C has no process. Nearer than form C: `push/trio-memory` and the process of `push/possible-averages`.
- *Known:* pairs as such a process (Kraichnan; Leith 1971, from memory); squares that mend negative spectra beyond pairs in electron theory ([arXiv:1408.6163](https://arxiv.org/abs/1408.6163), summary only); a non-Gaussian part added to the pairs' noise ([Krommes 1996](https://www.osti.gov/biblio/283825), summary only; worth reading by whoever goes on). No novelty claimed.
- *Choices, forced by nothing:* noises independent; Gaussian strangers; which eta; bare or dressed C and G; the cut at three strangers; the smallest square.

## 7. Entry for the lab book (Ada enters it)
*Question.* Can a loss and a noise with memory, one line per swirl, carry the loop and stay possible? *Reasoning.* The loop relates two pushes whose pushers share strangers; a square of strangers is always possible. *Outcome.* No form; first page judged unsound as worded. *What broke:* the square is safe because of the shares, and with C from averages these are already counted; without them the loop has no sign. *What it taught:* say first which part of the push is loss and which is noise, before asking what the noise must know. A series read at energies no flow has shows a fault of the reading, not of the flow.
