# Version 10, a gas of swirls: page of Hallveig
**Status (29 December 2026, evening).** *Question now:* is there an object whose meetings follow from the fluid equations with nothing put in? *Judged* (`judge/push_v10_gas_of_swirls_derivation.md`; the page as a whole was found UNSOUND, its basic identities sound with limits; section 3 now uses the judge's wordings): where u is less spiky than a Gaussian, a wall flow's whole swirling motion isn't a sum of independently placed swirls. *Withdrawn:* that weak meetings are version 2's equation; that a gas can't be sparse in shear; that a gas is out for "the swirls that carry u". *Open:* a gas plus a part that follows it; a gas whose swirls know of each other. *Unjudged:* 5a to 5c. *Next:* section 5d.

## 1. What is known
**In our record** (words searched: Boltzmann, kinetic, collision, BGK, Chapman, Chavanis, wave turbulence, impulse, vortex ring, flatness, kurtosis, Poisson)
- Two scouts set aside the version with one relaxation time: it folds into forms we had, needs c in tau = c k/eps, and gives equal strength across and along the span in plain shear (`ideas/scout_2026-12-16.md` 5, `scout_2026-12-12e.md` 5).
- "Swirls as strangers" is in the record only as Gaussian or random partners. No page asks how many swirls there are per volume. In print it isn't new: Woodcock & Marusic 2015 extend Campbell's theorem to all moments of swirls placed at random on a wall, and de Silva, Woodcock, Hutchins & Marusic 2016 keep the swirls apart, which helps "in particular for the flatness (kurtosis) of the streamwise velocity fluctuations" (abstracts, read by the judge).
- Attached swirls placed at random have been weighed as a stress model (`prior_art_reports/I23_eddy_superposition.md`), not as a gas with encounters.

**In print** (read in part, from the open versions)

| Work | What allows its derivation | For us |
|---|---|---|
| Chen and co-workers 2004 (abstract and later summaries only); 2024, arXiv 2401.17229 | nothing small: "a single free relaxation time". The collision law is a form chosen for the unknown terms. A 2025 paper (arXiv 2512.06433) quotes 6/7 k/eps for it "based on the fluctuation-dissipation theorem"; I haven't checked that | no encounter in it. One time for all directions keeps vv = ww in plain shear, whatever the time |
| Bouchet, Nardini & Tangarife 2013, arXiv 1305.0877 | weak forcing and friction: the jet turns over many times while it changes; their alpha | our swirls and mean flow change equally fast |
| Chavanis 2001, cond-mat/0107219 | many weak vortices, in the plane. For a smooth vorticity field his theory keeps one free parameter, "the coarse-graining mesh" | the size of a piece is put in; see statement 3 |
| Deng & Hani, arXiv 2104.11204 (abstract) | waves: weak exchange, large box | our exchange is as fast as anything else |
| Levinski & Cohen 1995; Shukhman & Levinski, arXiv physics/0212101 | a law for one compact swirl of any strength in shear, through its impulse | a later paper, co-written by Levinski, calls it inconsistent; see section 4 |
| Soliton gases (from memory, not read) | dense, yet exact: meetings only shift the partners and come in pairs | needs a flow with endless conserved quantities; ours has a few |

A gas needs **two** small numbers for two different things. *Sparse* (little of the space filled) gives the encounter law. *Short flights* gives a viscosity. We don't need the second: the law can be solved without it. So the brief's worry reduces to one question: **are swirls sparse, or is there something else that makes meetings simple?**

## 2. What an encounter is, exactly
Write the swirling motion as a sum of pieces, u = sum u_a, each free of divergence, w_a = curl u_a, mean flow U with W = curl U. Then, exactly, with all pieces adding up to the full equation (and the mean of the last sum taken out)

    d w_a/dt + U.grad w_a - w_a.grad U + u_a.grad W - W.grad u_a - nu lap w_a = sum_b ( w_a.grad u_b - u_b.grad w_a )

- Left: one piece alone with the mean flow. Right: **meetings are exactly by pairs**, b carrying and stretching a. b = a is the swirl's action on itself. Pressure is inside u_b (the field of a whole vortex, reaching far as 1/r³); it isn't a separate push.
- A uniform velocity drops out by riding along. The meeting terms together keep energy and momentum; one alone doesn't. (The mean flow feeds and viscosity drains, on the left.)
- *Limits (judge):* which piece "acts on" which, and how the subtracted mean is shared, are assignments. The far field 1/r³ needs a compact piece, and with mean vorticity a piece doesn't stay compact. How each piece keeps no slip at a wall isn't said.
- *Not given by the equations:* how to cut u into pieces. A molecule comes with its own border; a swirl doesn't. Any law we build must not depend on the cut.

## 3. Four statements, after the judge
**1. Strangers are never less spiky than a Gaussian** (JUDGED, theorem sound; in print before).
A velocity field that is wholly a superposition of statistically independent, Poisson-placed velocity fields, of any shapes and strengths, crowded or sparse, walls included, has F = <u'^4>/<u'^2>^2 >= 3 for every component at every point. *Why:* its fourth cumulant is a sum of (number density) times u^4.
*Size:* for Hill's vortices of equal strength in random directions, F - 3 = 1.94/(filled share of the balls) (`flatness.py.txt`; the judge's own integrals give 2674/1375). Other shapes give other numbers.
*Measured, used only to show a picture wrong:* in the wall-modelled large-eddy simulation of Stevens, Wilczek & Meneveau (arXiv 1405.0950, figure 4) the resolved streamwise velocity has F < 3 over part of the height, about 2.7 to 2.9 between 0.01 and 0.2 of it. **So there the whole swirling motion is not such a superposition.** The other two components have F above 3, the vertical one "between 3 and 4" from 0.05 to 0.5 of the height.
*Limits:* it says nothing where F >= 3; swirls that know of each other can have that too. It speaks of all swirls at one instant, while a gas law needs independence only of partners about to meet. A gas plus a part that depends on it isn't touched. A fixed number of independent swirls is no way round it in a large flow (my earlier page said it was).

**2. The first effect of strangers on each other** (JUDGED, identity sound).
From a sudden Poisson start, the part of the second time derivative of the pair average that involves two swirls depends on pair averages and the mean flow only, and equals that of a Gaussian start.
*WITHDRAWN:* "so a law for weak or brief meetings is version 2's exchange". Weak isn't brief. In a long weak meeting each swirl answers as the swirl it is, and that depends on its shape. From the third derivative on, one swirl's third and higher averages enter. The stop line of the brief is **not** met.

**3. Number of swirls** (JUDGED, with limits).
If a field is a Poisson superposition, the law of the whole field fixes the kinds and numbers of its swirls (apart from empty ones). Weaker and more numerous swirls at fixed pair averages tend to a Gaussian field. So their number is an unknown beside the pair averages. Flatness alone doesn't give it: number, shape and spread of strength are mixed in it.

**4. An estimate, no more** (JUDGED: headline unsound, withdrawn).
With one size l, one speed v, a sink of order one at every meeting and no other loss, the filled share is f ~ (a/c) S l/v, with a and c unknown. Nothing follows on whether real swirls are sparse.

## 4. A road I went down and left
In an unbounded uniform mean gradient the impulse of a compact disturbance of any strength, taken over a sphere, obeys dP/dt = -E P at that instant (E the strain; JUDGED). With mean vorticity it doesn't go on as a closed law for P: the swirl bends the mean flow's vorticity and leaves a wake that falls as 1/r⁴. Shukhman and Levinski show this for small disturbances. In pure strain it holds for good. *Withdrawn:* that no swirl in shear has a closed law for a few numbers; the judge names a vortex patch in the plane (Kida 1981) that has one.

## 5. What next, and what would stop it (written before any work on it)
**Hint.** u is less spiky than Gaussian over part of the height, v and w more. Perhaps **stirrers** (v and w) are a gas, and **carried momentum** (u) follows them. That u is bounded by the range of U at hand was my argument for it; the judge finds it unsupported, since pressure changes streamwise momentum too.
*First question:* can the equations be split that way without a choice, and what do the stirrers get back from the carried momentum? Motion uniform along the stream splits exactly but can't keep itself alive (judged, blackboard section 2), so the way back is the whole difficulty.
- *Stops it:* the way back needs a size or a time put in; or the stirrers' law is again fixed by pair averages at the order that counts; or v's flatness turns out to come from a few sizes chosen by hand.
- *If the split is forced:* write the stirrers' encounter, then lines, then the smallest test with exact draws.
- *If not:* next object is the dense gas (swirls that avoid each other), and the question what in the fluid equations keeps them apart.

### 5a. Splitting by origin: exact, and empty (added after the judge got statements 1 to 4; unjudged)
**Statement 5.** Between still walls, with a steady drive on the mean flow only, write u = c + s, both free of divergence and zero at the walls, both carried by the whole flow:

    ds/dt + (U+u).grad s = -grad p_s + nu lap s
    dc/dt + (U+u).grad c = -grad p_c + nu lap c - u.grad U + div <uu>

c is all motion that began as mean momentum moved from its place; s is the rest, whatever stirring there was at the start. They add up to the exact equation, with no choice of size or time. Multiply the first by s and integrate: carrying and pressure drop out, so d/dt (1/2) int s² = - nu int |grad s|². With walls 2h apart, int s² falls at least as fast as exp(-pi² nu t / 2h²). **So in any lasting state s is gone: all swirling motion is carried momentum, v and w included, turned round by pressure.**
*What it means here:* stirrers have no store of their own that could make them a gas; they are renewed from c all the time. The split by origin is forced, and gives nothing. *Limits:* walls (or a finite box with the plane average of s zero) and viscosity; at high speed the bound on the time is long, the end is the same.

### 5b. Splitting by direction (hint)
In plain shear v obeys a linear law without the turning motion in planes along the wall (e = du/dz - dw/dx), and e is driven by v. The way back is swirl on swirl only, mostly e on e. Three marks against a gas here:
- For motion uniform along the stream e on e gives v nothing. So the way back needs streaks that vary along the stream, and how fast they vary has to come out, not go in.
- The first effect of e on e after a sudden start of strangers is fixed by pair averages (statement 2); what follows later isn't.
- With the Hill estimate, a flatness of v between 3 and 4 means a filled share of 2 or more: swirls that carry v are crowded as well, if they are strangers at all.

### 5c. What is done for crowded molecules (hint; papers read in part)
The standard theory of dense liquids (mode coupling) closes the memory on products of pairs. Bouchaud, Cugliandolo, Kurchan & Mezard (cond-mat/9511042, abstract as given by a search) call it the same scheme as turbulence's direct interaction, so crowded leads to version 2's pairs. Its known fault is ours too: memory that never ends where the real liquid's does.
Janssen & Reichman (arXiv 1507.01947, pp. 1-3) put off the guess: a pair's memory is made of fours, theirs of sixes, and so on, "free of any fitting or rescaling parameters". Each step's kernel is a sum of squares. A step higher does better for hard balls, though "no small parameter exists in our approach". They keep "diagonal" groups only: each member is disturbed on its own.
**That last cut is not allowed for swirls** (by hand). Let a frozen random uniform velocity V carry a group with waves k_1..k_n. Exactly, the group's memory is <exp(-i V.(k_1+..+k_n) t)>, which is 1 for a trio that closes. If only squares of each member's own coupling are kept, the kernel holds the sum of |k_i|² instead of |sum k_i|², so the closed trio forgets. The signs between members are lost at every step, so **no number of steps mends it**; the cross terms between members disturbed by the same partner are needed on every rung. Also, their theory stands at thermal equilibrium, where the averages at one time are known; ours aren't.
*Not new for us:* our own ladder with cross terms is a yardstick, out of reach between walls (`push/rungs/page.md`).

### 5d. Next (written before any work on it)
The judge's first finding opens a door I had shut. **Swirls that aren't weak on themselves, but weak on each other:** each is followed exactly under its own action and the mean flow, and answers a partner as the swirl it is. The object is then the law of single swirls, shape included; pair averages come out of it.
*What allows it:* a swirl's action on itself large against its partners'. That is a claim, and it has a number to be judged by.
*By hand first, on the smallest system with known answers:* (1) the second-order law for such swirls, with every choice listed; (2) does it keep energy and positive energies, and ignore a uniform ride; (3) which cut into swirls, since statement 1 forbids strangers where F < 3.
*First look (hint).* Let f be the law of whole single swirls, counted without regard to place. If a meeting turns each incoming swirl into an outgoing one, f after the meeting is f before it, moved along: so it stays a law of possible fields, and every energy built from it is positive without a cap. A partner so large that it only carries the swirl changes its place and not f: a uniform ride drops out. Those are two of the demands that broke version 2's forms. *The price:* f lives on all shapes a swirl can have, which is far too many numbers unless something in the equations narrows the shapes; and a second-order law cut out of this picture need not keep either gift, which is the first thing to check.
*Stops it:* the swirl's border has to be chosen; or the partners together act as strongly as the swirl itself, with nothing small left (crowded: with the Hill estimate v's flatness means a filled share of about 3 to 5); or it needs the whole flow to be followed.
*After that:* flights ended by a wall or by shear before a meeting is over.

**Choices made so far, and what forces each** (list extended by the judge). Forced by nothing: the cut into pieces, the assignment of the meeting terms and of the mean; Hill's vortex, one strength, random directions, the ball as filled share; flatness at one point as the test; a sudden Poisson start and the second derivative as "a first effect"; all of the estimate in statement 4; the sphere in section 4; one large-eddy simulation as the evidence. By definition of "strangers": independence of all swirls at one instant, unlimited number.

## 6. Lab book entry
### Are swirls a gas of strangers? (Hallveig, 29 December 2026)
**Question.** Can an encounter law for swirls follow from the fluid equations with no relaxation time, and what small number allows it?
**Reasoning.** Meetings can be written by pairs for any cut of the flow into pieces. Independent swirls give fourth cumulants of one sign: kappa_4 = sum n u^4 >= 0.
**Outcome.** The whole swirling motion of a wall flow isn't a sum of independent swirls where F(u) < 3 (one large-eddy simulation). No small number was found. No encounter law yet.
**Label.** JUDGED with limits for the theorem and its use (`judge/push_v10_gas_of_swirls_derivation.md`); the page around it was found unsound and is rewritten.
**What broke.** Of the picture: "all swirls are strangers at one instant". Of my reasoning: I read one derivative at one instant as a whole law, and took weak for brief. I also called a scaling with two unknown constants a result.
**What it taught.** F < 3 excludes strangers; F >= 3 says nothing. An agreement at the first order after a sudden start can't tell which law one has.
