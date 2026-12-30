# The one repair of the step on the desk: ties between the newcomer and smaller swirls (Marit, 30 December 2026)
**The gap (desk, c355b636):** a larger swirl d can join the newcomer a to a smaller swirl e, through a trio (d, a, e). The declaration had nothing for it. This page adds it to [carried_form.md](carried_form.md) with [the three answers](carried_form_answers.md). Without such ties all formulas below go back to the old ones. **By hand, unjudged. I have worked no row with it.** The word stays: stated starts.

## 1. What the tie is: forced
With d's course given (d is part of V), the trio (d, a, e) is linear motion that mixes a and e:

    da/dt = L_a a + K(t) u + B(u,u) + f_a ,        du/dt = S(u;V) + a M u + K'(t) a                          (7)

K has the entry A_a d(t) at e, K' the entry A_e d(t). Nothing is chosen here. d's own share, A_d a e, comes when d enters, by the old rule with B_d = A_d a e.

## 2. The step with ties
Put singles and pairs in one list, y = (u, u u). Then everything a gets from the small ones, and everything it does to them, is again one line each:

    what a gets:              B^ y  =  K u + B(u,u)
    what a does at s, per unit of a:   m(s) = < d(dy/dt)/da >  =  ( K' + M <u> ,   M r + r M^H + K' <u>^H + <u> K'^H )          (8)

U^(t,s): the small law's answer of the averages of y at t to a small change of them at s (singles to singles, singles to pairs, and so on). For singles alone it is the ordinary answer G(t,s). Then, in place of (3), (4), (5) and the middle term of (6):

    Sig(t,s) = B^ U^(t,s) m(s) ,          N(t,s) = B^ < y(t) y(s)^H > B^^H                                          (9)
    < a y(t) > = int U^(t,s) m(s) C_a(t,s) ds + int < y(t) y(s)^H > B^^H g_a(t,s) ds                                (10)
    middle term of (6):   < a (M u u^H + K' u^H) > + its transposed conjugate                                       (11)

g_a and C_a as declared, with these Sig and N. (1) is unchanged in form and counts, as answered: for r, for X = < a u_b u_c >, and now for < a u_e >, each averaged over a larger course as a whole.
**The two-time table in (9) has three kinds of entries:**

| Entry | Taken from | Forced? |
|---|---|---|
| single with single, < u(t) u(s)^H > | the small swirls' own two-time averages, C, which the form already gives from their entry, changed by every later step through (1) | yes: the form has this object already, and a second value for it from claim (4) would contradict it |
| pair with pair | claim (4), as before | no, listed before |
| **single with pair,** e.g. < u_b u_c(t) u_e(s)^* > | **claim (4) for the longer list:** the excess fades as a nudge does. For t > s: [ U^(t,s) applied to the one-time table of y at s ], entry pair-single; that table holds r, X of small trios, and r r + r r | **no. New unforced choice** |

The third kind is needed as soon as a is tied to e and drives b, c while e, b, c meet in a trio of their own. It is of the order of a small trio's exchange.

## 3. One check I did by hand
*Ties only (B = 0, M = 0), small swirls in linear motion.* Then (9) and (10) read Sig = K G K', N = K C K^H, < a u > = int G K' C_a + int C K^H g_a. This is what one gets by solving (7) for u and putting it into a's equation, with no term dropped. **So given d, a step with ties alone is exact, for any strength of d,** not only to second order. It is linear motion and must be.
*Not checked:* anything where ties and exchange act together; equal energies with the new ties. By my own rule I should try equal energies first. I leave it to the desk on purpose, since its row is just that, and a maker's pass would be worth nothing there.

## 4. Choices added
| Choice | Forced by |
|---|---|
| Claim (4) for a single swirl beside a pair | **nothing** |
| The step stays second order in a's coupling to *pairs* (M, B), ties kept whole | ties are linear motion, so an exact answer exists and is used; that M and B stop at second order is the old choice |
| Size order when d is *smaller* than the trio it carries (check 5a, second part) | the old rule, applied: **the largest swirl of the net enters last,** also when it is the carried one. Then a small carrier is simply one of the small swirls. No new rule |

**What the repair doesn't mend:** the unknowns are still functions of whole courses, and there are more of them now (U^ on the longer list). It makes the form complete, not usable. This was the one repair; if a further gap turns up, the form is incomplete and I take it off the desk.

## 5. What the desk found (added 30 December 2026, after its last word; `push/desk/step_a/lines.md` on `claude/v7-kept-and-dropped`)
**Passes at equal energies on a five-swirl net with a tie, by one sentence of the declaration; a second reader upheld it with a program.** Not a judge's ruling.
- *On what it hangs.* The newcomer must enter in endlessly many weak pieces. Taken in at one go, the small trio's exchange misses by .08; in n pieces by .08/n. That reading was *chosen* in the declaration.
- *My own sentence against me.* The declaration also says "a check to second order is allowed, and a failure there counts". Read as making one step count, **the row fails.** I leave the sentence as it was: changing it now would be mending a rule after seeing the result.
- *Wording settled:* d's nudge of < a e > is answered by the whole law, < e b c > included. That is what "the whole answer is averaged" in the answers means; it wasn't written for this case. Without it the row fails (+.143).
- *Three unforced choices:* claim (4) in d's push on X; claim (4) for a single swirl beside a pair; weak pieces.
- *Away from equal energies,* third order in the couplings, a net with energies .6 to 2: five of six parts are off by 1 to 11%, the sixth, a small one, is **three times too large** (.0623 against .0204). Nearly all of that comes from the newcomer's push, thus from claim (4).

**Closed by me as a form.** It is right where its claim is exact by itself, and off by up to a factor of three where it isn't. It needs functions of whole courses, so it can't be used for a flow. *It would reopen with* a statement on how a chance excess of small pairs fades away from equal energies that doesn't have to be assumed.
