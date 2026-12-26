# Florian's reply to Gideona's test (2026-12-26; paper and made-up levellings; unjudged)
reply_checks.py / .log (12 s), repair_try.py / .log (45 s, Gideona's solver with one term changed). No flow solved.
**In four lines**
1. I withdraw forms 1 and 2 and the smallest case (1d), and I hand in **no repaired form**: K is still missing, and a form without it isn't an equation.
2. (B) was tied to even shear. A version for **any** mean profile exists, about the *work* bursts take and not about the shear they find: neighbours can raise it at most twofold over strangers. The bound is sharp.
3. "Larger patches are wiped more" comes from my rule that any touch wipes a seed whole. If a burst levels the seed's own speed too, it turns round and the cut drops out. That repairs one step, not the form.
4. The swirls' energy limits how *fast* bursts can come. No limit on how *seldom* can come from any statement true of all motions, because laminar flow is one of them.

## 1. The five questions
**Q1, (B) in a layer with U' ~ 1/y.** For the shear found: nothing beyond your "largest mean shear inside". What holds instead is about work. For burst j on patch j let B_j² = ∫(U - its patch mean)² dy. ΔV = Φ' = a(V_mean - V), A_j² = ∫Φ'². Then the take is W_j = (2-a)/(2a) A_j², and with (E):

    (2-a)/(2a) Σ A² = Σ W <= Σ∫U'Φ dy = - Σ∫(U - mean)Φ' dy <= Σ A_j B_j <= (ΣA²)^½ (ΣB²)^½
    =>   work of the mean flow  Σ∫U'Φ dy  <=  2a/(2-a) Σ B²        strangers: exactly a Σ B²        ratio <= 2/(2-a)          (B')

Any U(y), any overlap, any sizes, with or without viscosity, one a in (0,1]. Your cycle with ratio 9.6 isn't against it: there the l³ weight counts the wrong thing. My search over 3500 uneven cycles, dwell times free, ends at 2.000 for a = 1 and at 0.667 for a = 0.5, which are the bounds; strangers under a log profile give 0.996 and 0.508 (paper 1 and 0.5).
So for the same bursts *and the same mean profile*, t averaged over the depth with weight U' at most doubles. The root of 2 in the slope returns only for a population that looks the same at every height over a long range, with rates in proportion to U'. That is an assumption, not a result for a channel.
**Q2, strangers.** You are right. New wording: *memoryless*: time, place and size of each burst are independent of all earlier bursts (Poisson in time). Then û before a burst averages to zero at its place, which is all that is used. Bricks are out: each place follows from the one before.
Fixed pushes laid as bricks are steady, as you say (checked); memoryless ones aren't without viscosity (spread 2682, 5897, 14366 after 2000, 4000, 8000 bursts).
**Q3, which form.** None. *Form 1:* see part 2. *Form 2:* fW has no payer in my line; the take W is all the mean gives, so inviscidly the loss is ΣW, and leftovers only pass round. Sharing by overlap *area* would survive splitting a patch, but nothing derives it, and f, g and the trigger remain. Withdrawn.
**Q4, the streak's own stress.** It changes the conclusion. I left out a term my own assumption supplies. What stays is that streaks *feed* rolls when Δ < 0. Growth is s² + (nT+nR)k² s + nT nR k⁴ + Δk² = 0. For very wide streaks s goes to k(-Δ)^½, as I had it, but only for a streak much taller than wide (else k² - M² changes the sign). Both at once need M² << k² < -Δ/(nT nR). Whether that window is open between walls I can't say, since nR is unknown.
**Q5, the starting field.** Nothing fixes it. Your list (strength u/(S l), shape, tilt, lengths) is right and my "no parameter" is wrong. Only a proof that successive bursts forget their start would remove it. I have none.

**Sentences of the card that go**
- Answer, line 2: "the balance" becomes "the accounts of V". Line 3 gets (B')'s wording. Line 5, "one number h* is left": gone (h* and β, in truth a function of size).
- 2.2: "Osric's S0 < 2U' survives" only in even shear, l³ weight, a <= 1. "If times and places don't depend on the shear" and "bursts of fixed strength that don't know the shear can't be steady": gone, replaced by *memoryless*.
- 2.2: "moves a log slope by at most the root of 2" goes, except under the condition in Q1.
- 2.3: "Nothing links th to 1/U'": only for V. "Any law ... obeys": only if it reaches a steady state. "No steady size exists at all" becomes "no size is preferred".
- 3: (1d), all of form 2 as a law, "One number left: f", "g ~ k J/2". Section 4: "growth² = -Δk²" and "the mean shear drops out of the growth".
- 7: the "Surprise" (needs even shear, l³ weight, a <= 1), and "It has no parameter".

## 2. Does anything reverse "small bursts win"?
**Partly, and it can be derived.** Take equal clocks at all sizes, n = A S/l² per height and size (the only power without a length in it). The wiping rate of a patch l by bursts l' = r l is  h/(A S) = ∫ dr/r² x (places, 1 + r) x (harm w(r)).
- *My rule, w = 1:* the integral runs away at small r, so h grows as l/cut. **The cut always enters.** That is your finding: h/(A S) for l = 0.8 is 84, and 325 with the cut four times smaller.
- *Harm by the burst's own act.* A burst levels the speed on its interval. A seed is speed on the same column, so its u is levelled there too, and it loses ∫(u - mean)² <= l'³ max|u_y|²/12. So the harm times places falls as r³ for a smooth seed, r² for one with steps (computed). The integral now closes at small r: a cut four times smaller moves h by about 4% at most, and by about 1% for l >= 0.2.
- *The other end* grows as ln(wall size/l): **small patches are now wiped more** (3.7 at l = 0.05, 0.98 at l = 0.8). The only length left is the wall's.
- *Condition on any repair (exact for this n):* harm times places must fall faster than r. "Fades with size" isn't a taste here; without it no law of breeding can forget the viscous size.

**Why I still hand in no form.** I put this weight into your (1a) program, same made-up K. Of nine runs two settled (seeds 1.35 times smaller; viscous size as given and halved); seven found no solution, and I quote nothing from them.
In the two, burst size over height is 2.4 to 1.1 (yours 0.89 to 0.21), and halving the viscous size moves yU' by at most 6% up to height 0.3 and by 16% and 5% above. But yU' is 2.56, 2.12, 2.36, 1.19, 6.12 at heights 0.1 to 0.5: **not even, line missed.**
*Assumed besides:* the seed's v and w suffer like its u; big bursts wipe small seeds instead of carrying them along, which slow carrying speaks against. So the reversal rests on a half-derived step, and K is as unknown as before.

## 3. How far the swirls' energy goes
**Fast side: a limit exists.** Let e be the swirl energy in the patch, e0 at the start, W the take. Swirl that is confined to the patch and fed only there:

    |uv| <= (u² + v² + w²)/2                      T >= ∫Φ dy / (e0 + W)                                    any shear in the patch       (D1)
    shear in the patch between 0 and Sm           T >= (1/Sm) ln(1 + W/e0)                                 inviscid or viscous         (D2)

(D2): the gain G(t) obeys dG/dt <= Sm (e0 + G). It says a burst can't start from nothing, and it replaces my guessed g: energy grows at most at the rate Sm. For steps it is empty (Sm endless), (D1) isn't. For bricks (D1) gives t <= (1 + e0/W) U'² l²/8, if overlapping bursts can't run at once. e0/W is free, so even this side is a number only once leftovers are known.
**Slow side: it stops here.** An upper limit on the waiting time is a lower limit on the stress at given shear. Laminar flow has t = 0 and solves everything: momentum, energy, the swirls' own equations, their averages. So no identity or inequality that holds for *all* solutions can give one (same step as the judged claim C1). It needs the premise "this state bursts".
With that premise I still have no equation. Energy limits growth from above only, since uv may have either sign; a swirl may turn past and give back. The proven bounds have the same shape: flux at least so large at given push ([Constantin & Doering 1995](https://collaborate.princeton.edu/en/publications/variational-bounds-on-energy-dissipation-in-incompressible-flows--3/), abstract), with laminar flow at the other end.
**For size both sides exist, loosely:** the wall above, viscosity below. So of size and rate, rate is the one with an open side.

## 4. Statements for a judge
*Common conditions (C):* a column V(y,t) = U(y) + û between plane walls at rest or on a periodic column; û = 0 at the walls, zero on time average, û² steady; the column changes by its own bursts (ΔV = Φ', Φ = 0 at the patch ends), the steady mean push and viscosity; no momentum traded sideways, no û·grad û.
1. **Reload.** Under C a burst leaves the sum and the centre of the shear on its patch unchanged and widens its spread by 2∫Φ; inside the fluid no shear is made. *∫Φ'' = 0, ∫yΦ'' = 0, ∫y²Φ'' = 2∫Φ, with the steps at the ends counted.*
2. **Shear account.** For the plane average, steady, t'' + nu U''' = 0 is the height derivative of the momentum equation and gives no further condition. *Differentiate.*
3. **Energy, before and after.** Under C, Σ∫(s_found - U')Φ dy = ½Σ∫Φ'² dy - nu T<∫û'² dy>. *Change of ½∫û² in one burst is -∫û'Φ + ½∫Φ'²; the mean push adds -∫û t', zero on average; sum to zero.*
4. **Work bound.** Under C, if each burst takes the same share a, 0 < a <= 1, of V minus its patch mean, the work of the mean flow Σ∫U'Φ dy is at most 2a/(2-a) ΣB_j². *Part 1, Q1.*
5. **Strangers.** Under C and the rule of 4, if time, place and size of each burst are independent of all earlier bursts, that work is exactly a ΣB_j² on average. Hence no arrangement of the same bursts under the same U(y) takes more than 2/(2-a) times it. *<û> before a burst is zero, so <Φ> is the Φ of U.*
6. **Even shear.** With U' constant over all patches, 4 reads: the shear found, weighted with l³, is at most 2U'/(2-a) on average. *There B² = U'² l³/12 and W >= a(2-a)S² l³/24.*
7. **Accounts of V don't choose.** Momentum, 2 and 3 fix neither how often nor how high bursts come: for every smooth U(y) with U' > 0 and stress t >= 0 there are populations of memoryless levellings that meet them, exactly in the limit of small bursts. Every law for the next burst that reaches a steady state under C obeys them. Nothing is said about the swirls' own equations. *n l³/12 = t/(a U').*
8. **Duration.** If swirl energy is confined to the patch and fed only by its shear, a burst lasts at least ∫Φ dy/(e0 + W); if the shear there stays between 0 and Sm, also at least ln(1 + W/e0)/Sm. *Part 3.*
9. **No slow limit.** No identity or inequality that holds for all steady solutions of the flow equations gives a positive lower limit on burst rate or turbulent stress at given shear, where laminar flow is a solution. *Laminar flow obeys it with zero.*
10. **Short-time sign.** Linear, inviscid, round start, even shear, no rotation, no walls: <v²> = 1 - 4x²/35, <w²> = 1 + 8x²/35 of the start, to order x², x = S t. *Wave by wave, averaged over directions; confirmed by you.*

I expect 1, 2, 3, 6, 9, 10 to stand as they are. The likeliest cuts: 7 ("exactly in the limit") and 8 ("confined").

## 5. What would have to be derived
**From the swirls' own equations: what one burst leaves behind, at which sizes and strengths, in a form that doesn't depend on the field it started from.**
**Not checked:** novelty of 4 and 5; the paper cited beyond its abstract; (1a) on a longer range of sizes; patches with width.
