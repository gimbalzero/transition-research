# Version 2.2's miss in the longest streak: a second hand (Ealhswith, 29 December 2026)
**Status:** part A written and pushed before I read section 3f's explanation on `claude/kaneda-shear` (838669fd1). Paper, one small geometry calculation, no run of any form. Unjudged.
**Not fully blind:** this afternoon I had read their older section 3b, with its guess that a strong streak is itself a main flow for the waves on it. Of 3f I took the lines, the table and the data logs only.

# A. My own answer
## 1. The exact balance
Shear U = S x2 e1, wave k = (0,0,K) (the longest streak has K = 1), viscosity nu, stirring f. p + q = k, so p1 = -q1. For this wave u3 = 0 and pressure acts on u3 only:

    d u2(k)/dt = - i K sum_(p+q=k) u3(p) u2(q)  - nu K² u2(k)  + stirring
    **0 = 2 f - 2 nu K² R22 + X22,      X22 = 2 K sum_p Im < u2(k)* u3(p) u2(q) >**

- **S stands in no term.** Neither work of the shear nor pressure from it: both go with k1. For k = (0,k2,k3) the same holds for the whole cross-shear motion (u2,u3).
- **The net exchange is no evidence of its own.** Settled, X22 = 2 nu K² R22 - 2 f whatever the closure. "The streak is drained too slowly" and "R22 is too large" are one statement, said twice.
- The trio average obeys (d/dt - L_k - L_p - L_q) < u2* u3 u2 > = products of two pair averages + fourth-order ties. The shear acts in L_p and L_q: that is the only way it reaches R22, together with the partners' own averages.

## 2. The two closures beside it
X22 = gain - loss, term by term, ages r before now:
| Term | Exact | Form (Kaneda's step, shear in full) | Pairs |
|---|---|---|---|
| gain: partners beat into the streak | K² sum of C33(p) C22(q) - C32 C23, kept while the streak remembers, plus ties | the same products with C = G R, memory G_k G_p G_q | the same with its own C, memory G_k |
| loss: the streak makes a ripple in q, p carries it back | the streak's C22(k), partners' C(p), answer of q, plus ties | the same, all three memories multiplied | the same with its own C |
| three swirls forgetting *together* | in the ties | left out: each forgets alone | left out |
| being carried along | cancels among the three | taken out by reading on paths | counted as forgetting |

So with g and l the sums behind gain and loss: **R22 = (2 f + g)/(2 nu K² + l).**

## 3. What it can't be
1. **Not one memory that is too long or too short, with the same partners.** Scale all ages by one factor: g and l grow together, and R22 moves towards g/l. The streak loses on balance (X22 < 0), so g/l lies below it: a longer memory always lowers R22, a shorter one raises it. Pairs count carrying as forgetting, so theirs is the shorter memory; they should have too much u2, and they have too little (.89).
2. **Not old ages handing motion back.** I had expected shear to turn the drain round at old ages, which would have fitted both signs. *Refuted by my own check* (`streak_22/kernel.py`: waves much smaller than the streak, pressure, turning and straining in full, no loss): the drain weakens with age, to about half at S times age 3, and doesn't change sign up to 6.

## 4. What is left, and why here and not in tilted waves
**The loss l too small, or the gain g too large, by a moderate amount.** With loss alone at fault, R22 at 1.25 asks for 2 nu K² + l one fifth too small; .89 for pairs, one eighth too large. Two causes fit that:
- **(P) the partners:** their spanwise motion u3, which does the draining (l goes as their R33), has the wrong strength or lean in the closure;
- **(T) forgetting together:** p and q are nearly opposite waves and ride on the same larger motion. What bends both alike doesn't undo their product, but the closures multiply their losses. Then l is too small. *This fits the form and not pairs,* which leave it out too. So T alone can't be the whole story.
**Why the streak.** A tilted wave has terms with S that set its level (pressure, turning of its wave), and it is swept through the net in a few 1/S, so an error of the exchange has little time. A wave with k1 = 0 stays, and only exchange, viscosity and stirring hold it. The error in l goes into R22 nearly in full, and then with a factor (S x lifetime)² into u1².

## 5. The one number
**The partners' spanwise energy: u3² summed over all waves with k1 not 0, form over draws and pairs over draws,** from the saved states of R5 (net 17.5, t 20 to 30; pairs t 10 to 20). *Written before I know it, or whether it has been read.*
| Result | Then |
|---|---|
| form at .90 or less, and pairs at 1.05 or more | P: the partners are wrong first, the streak follows |
| both within .05 of 1 | not P; the fault is in the memory of the trio |
| form 1.10 or more | P is refuted for the form: more draining partners and still too much u2 |
| else | no word |
