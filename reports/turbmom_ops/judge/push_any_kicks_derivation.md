JUDGE REPORT  mode=DERIVATION  item=push any-kicks (`push/any-kicks/page.md`)  commit=84eeb62ddadbf6e6ffa48875605b04d5381bf0dd  (Wulfwynn, 2 January 2027)

# VERDICT: SOUND WITH LIMITS for the lemma, if "averages" means one strength per swirl. UNSOUND as worded for "however its kicks are labelled" and for "A law must carry a memory ... or averages of more than two swirls"
If a white trio-kick process closes on swirl strengths alone, from every start, its rule is the old family. That is right and short. But "closes on present averages" has a second reading the page's own words allow (all pair averages, those between copies or kinds included). There the claim is false, by an explicit process inside the class.
[H] by hand, [K] own programs (`own.py`, `sib.py`, `kinds.py`, `digits.py`, logs beside this), [R] rerun.

## Verdict per claim
| Claim | Ruling |
|---|---|
| (1) Equation (1) | SOUND WITH LIMITS: Stratonovich only, strengths set by true averages; "nothing else enters" incomplete |
| (2) Step 1, splitting at a stranger start | SOUND, for every label, any number of copies, shared and correlated kicks |
| (2) Step 2, same G later | SOUND if R is one strength per swirl. **UNSOUND** if R holds averages between copies |
| (2) Step 3, bold conclusion | SOUND for strengths only; **UNSOUND** as worded |
| (3) A real result? | A small lemma; the rest restates the word "closes" |
| (4) Small check | Number SOUND; as a test of the claim, none: it couldn't fail |
| (5) "What it means" | **UNSOUND**: doesn't follow, and the page's own list of doors contradicts it |
| (6) "Hears its neighbours" | Well founded for stated quantities; the page doesn't state which |

## FINDINGS
**1. [decides] An escape inside the class: two copies of a swirl under one kick.** Crowd of M; swirl 3 has two copies, a and b, in each member. One noise per (A,B,C) drives trio (1,2,3a) and (1,2,3b) together; another drives (4,5,3a) and (4,5,3b) together. One motion per wave, real strengths, energy kept per trio, one noise driving several trios and copies: every word of "The class" is met.
- All starts are strangers, trio (1,2,3) at equal strengths, so its present push is zero. Then c = <u_3a u_3b*> grows, and it enters the push on swirl 1 [H, K]:

| rate of trio (1,2,3)'s push on swirl 1, change of strengths taken off | M = 1 to 5 |
|---|---|
| shared, neighbour (4,5,3) present | **-288** at every M |
| shared, neighbour absent | 0 |
| separate kicks, neighbour present | 0 |

  By hand: dc/dt = -24, and the push gains 2 phi_1 (phi_1 R_2 + phi_2 R_1) 2c, so -288.
- In an endless crowd this closes on present pair averages, c included (usual crowd argument, no error bounds given). Marched: energy constant to nine decimals [K]. No memory, no average of more than two swirls.
- *Why the proof misses it.* Strangers have c = 0. They fix G(R, c = 0), not G at the c that comes later. So step 2 fails for any pair average that is zero at all stranger starts.
- The page sees this for "several motions per wave" and puts it outside. It is the same mechanism with copies, inside. A kick with *fewer labels than one per triple* is just what makes copies of one swirl alike, so this is the case the page asks about.
- *What the escape isn't.* Turn to (3a+3b) and (3a-3b): the first is an ordinary single motion, the second is never driven, and in those terms each trio has the old form. So "no push of its own" depends on which averages are held, as Hildewynn's finding 3 said. Nothing shows that it gives the *fluid's* neighbour push, or that averages between copies mean anything in a flow. It is no equation.

**2. [decides for "what it means"] Averages per kind.** Frozen random strengths are in the class. Endless copies then close on the averages of *each kind*, not on one average over all.
- G may hold them, and steps 1 to 3 go through kind by kind. But the crowd's push is then the average of N_t over kinds, not N_t of the average.
- Example [K]: two kinds, same start; the neighbour acts in one only. Push on swirl 1: -.3115 against -.3126 from the crowd's strengths at t = .01; -.2118 against -.2141 at t = .03. Small here (1%), and not zero.
- So neighbours are heard through differences between kinds: present averages of two swirls again. (For like starts it begins one order later than the real effect.)
- The page writes R_k with no copy or kind, and never says which list R is. Unequal copies are fine in step 1 if R carries the copy; with one R per wave the process mostly doesn't close.

**3. [decides for "a law must"] The closing inference is a leap.** The page shows something about white kicks on trios. It concludes for all laws.
- Its own first list of doors has "processes with their own loss and noise set by averages". Those close on present pair averages and aren't bound to the old family: loss and noise can be chosen freely. So "A law must carry a memory ... or averages of more than two swirls" contradicts the next sentence.
- A rule G(R) without a white-kick process behind it can hold terms for neighbours. In settled weak exchange the exact correction is itself given by present strengths and losses (`judge/push_where_miss_audit.md` (b): "At given R").
- T0991 is about rules *exact for every law of large swirls*. It doesn't supply the missing step.
- "Stored in something that lasts" is right as a picture for these kicks. Strengths last too.

**4. [limits] Equation (1).**
- *Reading of the noise.* (1) has gain and drain, so it is Stratonovich. The page doesn't say so ("white in time" only; the earlier page writes "o dw"). In Ito, without an added drain, only the gain <|V_n u_k|²> appears, and energy grows. Adding the drain by hand gives (1) back.
- *Factor.* Standard noise gives 1/2 the sum. Harmless; it scales theta.
- *Frozen random strengths:* the average also runs over them. Later <J J' u u u u> doesn't split even where the swirls would, because the swirls have learnt the strengths. "Made of products of four swirls" omits this. At a start drawn without regard to J it is harmless: theta_t = the mean of J².
- *Strengths set by averages:* right if these are true averages, which vary smoothly. If a copy reads its own or its crowd's *momentary* average, V_n acts on the strength too, and products of six appear. Example, strength 1 + |u_1|² in one copy, all strengths equal: the first push at a stranger start is -6, -12, +18, where N_t = 0 [K]. In a crowd this fades with size.
- theta_t may then depend on all R, neighbours included. Neighbours can scale a trio's push; they can't make one where N_t = 0. The page doesn't say so.
- *Correlated noises:* covered; rotate them to independent ones.

**5. Step 1: SOUND [H, K].** For two different trios t, t' the remaining four legs must pair off. Two sets of three that share one leg and pair on the others are the same set. This holds per swirl *and* copy, for any label, for unequal copies and for one copy. Check: 60 random processes (1 to 3 copies, unequal strengths, 1 to 4 noises each driving up to 8 trio-copies with random signs): 672 rates, all exactly sum theta_t N_t [K]. Shared kicks driving two trios change nothing *at the start*.
- The page's reason, "different waves", isn't quite it: the independence of all swirls in all copies does the work, also for two copies of one wave.
- Under a shared kick a trio's own push later holds cross terms with the other trio (-16 of -112 in the page's net). They vanish at the start only.

**6. Step 2: the logic [H].** If one G, without age or start in it, serves all starts, then at time t the value is G(R(t)), and a stranger start with the same R fixes that value. Right, and it needs no Gaussian state at time t. It needs (i) every R that occurs to be reachable as a stranger start, which is finding 1; (ii) no age in the strengths (said under Doors); (iii) closing for *all* starts (owned under Choices).
- *Few copies:* the premise normally fails. One trio, one copy, strengths 1, 2, 1/2: half of the second-order rate (352 of 704) is unsplit [K]. So there the lemma says nothing. For endless copies closing holds in the limit at fixed time, and the lemma holds in that limit.

**7. [limits] Is it a real result?** Partly.
- *Content:* the rate at a stranger start is sum theta_t N_t whatever the labels. One line of algebra, useful, and it does settle the question for strengths only.
- *Restatement:* "so it is the same later" is what "closes, for all starts" means. "Hearing the neighbours **is** not closing on present pair averages" is that definition turned round.
- The step works for *any* process: a rule closed for all starts is fixed by its rate at strangers. For the fluid that rate is zero, so the fluid doesn't close. Nothing in it is special to neighbours.
- It doesn't say which processes close.

**8. [decides for the check] The small check couldn't fail.** The "unsplit part" is computed as full minus split. Calling the remainder "all from the part that doesn't split" is an identity. The second route (joint strengths less products) is the same identity term by term, because g is a sum of such products. The forecast -96 was already a judge's number, *defined* as the rate with the strengths' change taken off. A process with any labels, closing or not, would pass.
- Values right: -112, -16, -96 [R, identical; K]. It uses separate kicks, one copy, a process that doesn't close. It touches neither G, nor labels, nor step 2. It can catch a program error only.
- "Holds: -96 in full" is read correctly against its line; the line was empty. The order of commits is clean (claim and lines 2fb7cc62, program 84eeb62d).
- *[minor]* This -112 (separate kicks, strengths' change included) is not the earlier judge's -112 (one shared kick, strengths' change taken off). With a shared kick the full value is -128, and -112 with the strengths' change off [K, `digits.py`], as that judge found. Same digits, two quantities; the page doesn't warn.

**9. [limits] Doors left out.** Averages between copies, and per kind (findings 1, 2). Strengths that know the momentary state. Averages of one swirl beyond its strength (its whole chances), which are neither memory nor "more than two swirls". Rules G(R) with no process behind them. Starts restricted other than to "settled". Kicks on things other than single trios. Statistics uneven in space.
- *Wrongly excluded by the wording:* complex strengths (random phases, the usual random-coupling choice), and white random turning that shares a noise with trios. The lemma covers both: theta = mean |J|²; the cross terms are averages of three, zero for strangers [H].

**10. [limits] The demand "hears its neighbours".** Founded as an exact consequence in two stated cases, both judged before. (a) *Stirred, settled, weak exchange:* the first correction beyond pairs, at given strengths (E6). (b) *From a stranger start, unstirred:* third derivative of the energies, R's own shift taken off (4, -4, -170 on one net). Each on finite nets, with pair averages held.
- A white process shows its counterpart one derivative earlier, so "second order" here and "third derivative" there aren't the same order. The page says neither.
- Not shown: its size or sign in a real flow, or that it matters at walls. So failing it means "not exact", not "useless".

**11. Choices (rule 11): INCOMPLETE.** Owned: what "closes" means for starts. Missing: which averages are in R (decides the outcome); how the noise is read; true or momentary averages for the strengths; what "neighbours' push" means. Nothing is fitted.

## Known already
"White kicks with a noise per trio and endless copies give theta_t times the present push" is on record (`push/both-ends/changing_ties.md` section 3; shared kicks: `judge/push_shared_kicks_derivation.md`, which also noted that its argument covers related kicks and strengths set by averages). New: no need for endless copies or a given label at the start, and the argument through G. That white random couplings give an eddy-damped Markovian closure is textbook matter, from memory; nothing looked up.

## MAY be said
- "If a process of white (Stratonovich) kicks on trios closes on one present strength per swirl, with one rule for all starts, that rule is a number >= 0 per trio times the trio's present push, whatever the kicks' labels. The number may depend on the strengths."
- "At a start among strangers this is the rate for any labels and any number of copies, closing or not."
- "In such a process a trio whose own present push is zero gets none."
- "With averages between copies, or per kind of copy, kept as well, neighbours can be heard, as with several motions per wave. Whether rightly isn't known."
- "The program reproduces -96; it doesn't test the claim."

## MAY NOT be said
- "White kicks that close on present averages can't hear the neighbours, whatever their labels", without "one strength per swirl".
- "So every such process gives the old family, and nothing else, however its kicks are labelled"; "Labels decide only whether it closes, not what it closes on", without the same condition.
- "Hearing the neighbours **is** not closing on present pair averages."
- "White kicks with present averages are finished as a road to the whole law."
- "A law must carry a memory (two-time averages) or averages of more than two swirls."
- "Nothing else enters", for random strengths or strengths read from the momentary state.
- "The line holds", as support for the claim.

## NOT CHECKED
Papers and novelty; shear and walls; error bounds for endless copies; finding 1 beyond the second derivative by exact moments (the march uses the crowd equations); whether any process with averages between copies gives the exact first correction; the earlier judges' 4, -4, -170 and E6 (taken from their reports). `verify_logs.py` doesn't take .txt names, so I ran a copy of the program: log identical. No closed file opened, nothing refused, worktree unchanged, nothing of others touched.

Ledger: change Ada-0102-13. judged: "with limits". cause: "this form only". tested: add "judge: 60 random labelled processes at stranger starts; two copies of one swirl under one kick; two kinds of copies." happened: "With one strength per swirl: every such process closes on the old family or doesn't close. With averages between copies kept, a trio with no push at equal strengths is pushed through its neighbour (-288; 0 without the neighbour or with separate kicks)." why: "shown by hand and program for strengths only: one rule for all starts is fixed at strangers. Averages that are zero among strangers aren't fixed there." taught: "Say which averages a rule is told. A remainder defined as full minus split can't test where it comes from." Strike "a memory, or averages of more than two swirls". open: add "averages between copies or per kind, and whether they can give the exact correction; strengths that know the momentary state; rules with no process behind them." proof: this report.
