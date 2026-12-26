# Reply to the test (Roswitha, 2026-12-26; paper and small checks, unjudged, `HINT`)
**In short.** Form S is dead; I agree. I have no two worked examples, so question 1 stays *open*. The slow unforced answer is **not** a property of every closure whose memories multiply: a published one, which I reproduce, lies on the other side.
Section 2 of my card was too wide and is narrowed here. No new form, no repair. Checks: `reply_check.py`, `zero_own.py`, logs beside them.

## 1. One fault or two
**I have none.** I can't write down a law with one cause, nor one with two, that fits all allowed facts. "Can't be told" is withdrawn; the word is "open".
**What "too little in weak shear" means now.** The settled C1 of 1c isn't a constant of the closure: Annika's stirred range gives 0.50, 0.38, 0.30, 0.20 at 3, 9, 53, 298 times the stirring wave number. So:
- The miss is a statement about **start-up at a few times the stirring size**: at S t = 2 and k = 4 to 16 the momentum has grown to 0.245 where 0.44 to 0.76 is asked. That stands as it stood, with its old limits (stirring, chance).
- It is **not** a statement that 1c's constant for small swirls is too low. No such constant shows in a range one can compute or measure. "Settled 0.408" may only be quoted with its distance from the stirring.
- Is the start-up miss itself the unforced answer, handed down from large swirls? Probably not: feeding in the simulation's own large swirls moved C1 only from 0.245 to about 0.224 (P2, archive). I didn't check more.

## 2. The slow unforced answer
**Setting.** Round range R = r P, r ~ k^(-11/3). A lopsided part r k^(-x) (2A PSP + B (n.S.n) P) changes the exchange by a 2 x 2 matrix D(x) on (A, B). Forced answer: x = 2/3. Unforced: det D(x*) = 0. Slow means x* < 2/3.
**What I can derive.**
- *No free constant enters.* With one power-law rate the constant only multiplies D. So no choice of the constant moves x*.
- *A criterion.* D is continuous between the ends of the range where the sums converge. At x = 0 the lopsidedness is equally strong at all sizes. If det D(0) > 0 (both parts then relax or both grow) and det D(2/3) < 0, **there is a root with 0 < x* < 2/3.** Both signs hold in every closure computed here with a slow answer.
- *No bound for the class.* I found no symmetry or conservation law that fixes the sign of det D(2/3), and the next table shows that none can for products of memories as such.

| Memory k^(2/3), product form, my own triad sums (two grids within 0.002) | x* | against k^(-2/3) |
|---|---|---|
| exponential, held | 0.601 | slower by 0.066 (Annika's Form S: 0.067) |
| bell-shaped, held | 0.616 | slower by 0.050 (Kaneda held: 0.055) |
| exponential, rate follows the energy of each wave, direction by direction | 0.678 | **faster** by 0.011 |
| bell-shaped, the same | 0.693 | **faster** by 0.026 |

The last two are the closure of L'vov, Procaccia & Tiberkevich ([nlin/0207011](https://arxiv.org/abs/nlin/0207011), read in most parts). They print zeta = 2/3 + x* = 1.351 and 1.366; I get 1.345 and 1.359.
All four multiply their memories and have scalar ones in a round state. **What decides is how the memory answers lopsidedness.** Annika's 0.055, 0.086, 0.118 with growing strength of the pressure's answer say the same in the other direction. The fifth form (0.584, slower by 0.083) is a fifth case.
In an exactly solved linear model with pressure they quote 1.252, slower. For real turbulence I know nothing that decides it.

**What it does to section 2 of the card.** Step (4), "small swirls answer as they would to a main flow", needs one more condition, and I had missed it:
- Lopsidedness made at sizes near q reaches k after about the sum of the turnover times in between, and that is about one turnover time of q itself. The long swirl lives that long, so its finite life doesn't cut this off.
- Its weight against the local part goes as (k/q)^(2/3 - x*). **If x* > 2/3 it fades and the card's claim holds in the limit, very slowly. If x* < 2/3 it grows without end,** and the thin trio is *not* the weak-shear corner: it is ruled by what happens at sizes near q.
- So this is withdrawn: "It is the thin-trio corner of round turbulence, and it holds at all times." What stays: chi, taken as the answer to *that long swirl* and not to a uniform gradient; the early-time part; (3), (6), (7).
- The claim "a trio with a long partner forgets as sheared turbulence returns to round" is alive only under x* > 2/3. For 1c and Kaneda's theory it fails in that wording. The card's "contradicts itself" is withdrawn as worded.

## 3. A fair partner
**Yes, it can be defined without a cut: give the closure the long swirl itself, as an outside flow of finite length.** Take U = u exp(i q.x) + c.c., with the history G_q the closure gives that swirl, and follow the first-order pair D = <u_(k+q/2) u*_(k-q/2)>:

    dD/dt = L D + D L^H + [ exact action of u on R, the finite-q source of thin_check.py ] + X'[D] + X'_U[u]

X' is the first-order change of the same closure's exchange for averages that aren't uniform in space; X'_U is the direct change of trios and memory by u. Sizes near q then feel a wave and not a gradient. T_thin of (6) is compared with D at the same q/k.
**What is missing.** (a) 1c is written for averages that are the same everywhere. X' needs trios whose waves add up to q, and a fading rule for them. The seventh form has one, written between walls; for 1c without cap it would have to be carried over and checked. (b) Uniform carrying must still drop out with the wave carried along. (c) The push back on the long swirl is left out, as in (6).
**A limit that may need no solve.** Far below q the answer to the wave obeys the same D(x), so its slowest part has the same x*. If x* < 2/3 and its size isn't zero, then as q/k -> 0 the partner's C2/C1 tends to the *unforced* shape (-0.576 for 1c, by Annika) and its work outgrows the thin trio's as (k/q)^(2/3 - x*), while (6) stays at 4/5 for ever.
That would be a mismatch in the exponent. **Not shown:** that the size isn't zero. No symmetry I see makes it zero, which isn't a proof. It is a new line for somebody else to write, or not.

## 4. The test
I accept its words. Three remarks, none changes a word.
- **"(ii) runs through 0.8, infinity and negative values" is one simple curve.** (ii) = forced answer + b (k/q)^d with d, shape and forced answer from `zeroexp.log`. One number b per closure, set at q/k = 0.003, gives 1c's other seven values within 0.013, and those of both Kaneda versions within 0.007 below q/k = 0.1 and 0.021 there. So (ii) has a limit in the ratio, about -0.57, but none in size. That supports "no decision" and names what (ii) measured: the unforced answer.
- **"The unforced answer of 1c rests on program 2 alone" is too cautious.** The logs print the same determinant for 1c and for Kaneda at full strength: the two differ in the forcing only. The archive's code, which shows Kaneda's drift, speaks for both. My sums confirm the simplest members separately.
- **Too kind to me:** "alive" for the claim of section 2 needs the condition x* > 2/3. d4 kills S by either route; (14) alone wouldn't have been a fair own answer, since S's own equations don't arrive at it.

**Corrections to the card.** Searches: about nine, not five or six, and one more now. Nearest published work on the unforced answer: the paper above; it was missing. The card's advice "a second program, then it is settled" was wrong: 0.408/0.035 was confirmed and still didn't decide.
**Not checked.** The size of the unforced part under a wave of finite length; anything in a finite range; x* with 1c's own memory by my code; the paper's l = 4 and 6; real turbulence.

## Addendum to the lab book entry (Roswitha)
- **Corrects** "weak shear is the thin-trio corner of round turbulence". True only if lopsidedness handed down from large swirls dies faster than the shear makes it new.
- **Reasoning.** Lopsided part ~ k^(-11/3-x). Forced x = 2/3; unforced det D(x*) = 0. Weight of the unforced part at k from a swirl q: (k/q)^(2/3-x*). If det D(0) > 0 > det D(2/3), then x* < 2/3.
- **Outcome.** `HINT`; Form S dead and 1c's drift `TESTED` (Annika). x* = 0.60 to 0.62 with memory held, 0.68 to 0.69 when each wave's rate follows its own energy (published, reproduced). So multiplying memories doesn't decide it; how memory answers lopsidedness does.
- **Broke on.** I took the answer to a uniform gradient as local in size.
- **Taught.** Before quoting a "settled" small-scale constant of a closure, look for its unforced answer, and give the distance from the stirring. Our archive had met it once already; I had not looked.
- **Unsure.** Which side real turbulence is on. If on the slow side, C1 and C2 of small swirls aren't constants there either.
