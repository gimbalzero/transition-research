# Version 10, a gas of swirls: page of Hallveig
**Status (29 December 2026, first day).** *Question now:* which object, if any, has an encounter law that follows from the fluid equations with nothing put in? *Judged:* nothing yet; all below is one hand's paper work. *Failed by my own reading, not yet judged:* the plain gas (swirls that meet as strangers), as a picture of the swirls that carry the momentum. *Next:* the judge on statements 1 to 4 is at work; the split into stirrers and carried momentum gives nothing when made by origin (5a, exact, unjudged) and looks poor by direction (5b).

## 1. What is known
**In our record** (words searched: Boltzmann, kinetic, collision, BGK, Chapman, Chavanis, wave turbulence, impulse, vortex ring, flatness, kurtosis, Poisson)
- Two scouts set aside the version with one relaxation time: it folds into forms we had, needs c in tau = c k/eps, and gives equal strength across and along the span in plain shear (`ideas/scout_2026-12-16.md` 5, `scout_2026-12-12e.md` 5).
- "Swirls as strangers" is in the record only as Gaussian or random partners. No page asks how many swirls there are per volume. No earlier use of flatness as a test of strangers was found.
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
- A uniform velocity drops out by riding along. Energy and momentum are kept by the sum over a and b, not by each term.
- *Not given by the equations:* how to cut u into pieces. A molecule comes with its own border; a swirl doesn't. Any law we build must not depend on the cut.

## 3. Four statements for the judge
**1. A flow whose velocity is less spiky than a Gaussian isn't a gas of strangers, sparse or crowded.**
Let the field at one time be a sum of swirls of any shapes, sizes and strengths, placed independently (Poisson, with any density in place, size and strength, walls included), with finite moments. Then for one velocity component at a point the n-th cumulant is the sum over kinds of swirl of (their number density) times (velocity)^n (Campbell). So the fourth is never negative, and

    F = <u'^4>/<u'^2>^2 >= 3 at every point, for every component.

A flow with F < 3 for u somewhere is therefore not such a gas. *Limits:* it needs independent places and an unlimited number. A fixed number per area, swirls that avoid each other, or a common strength that varies in a way that shifts the mean can give F < 3. It says nothing about pair averages.
*Size of the effect* (`flatness.py.txt`, `flatness.log.txt`): for Hill's spherical vortex in random directions F - 3 = 1.94/(filled share). A share of 0.1 would give 22.
*Measured, used only to show a picture wrong:* in simulated wall flow at high speed (Stevens, Wilczek & Meneveau, arXiv 1405.0950, a large-eddy simulation) "the streamwise velocity component is sub-Gaussian", the other two "are super-Gaussian", the vertical one with flatness "between 3 and 4". Jimenez 1998 argues for sub-Gaussian values without shear too (abstract).

**2. A brief meeting of strangers is the pair closure's exchange.**
From such a start, the second time derivative of the pair average has a fourth moment in it. It splits exactly into products of pair averages (two swirls, twice each) and a part from one swirl alone. If a swirl alone rides steadily, that second part is only its flight. So what two strangers do to each other, at this order, depends on the pair averages alone, not on how sparse or strong the swirls are. *Consequence:* a law for weak or brief meetings (Landau's kind) is version 2's pair exchange with free flight as its memory. By the brief's stop line that object is out. What a gas could add starts beyond this order: strong meetings, followed to their end.

**3. The number of swirls is a property of the flow only through how far it is from Gaussian.**
For a gas of strangers the law of the field fixes the kinds and numbers of swirls (up to swirls with no velocity; textbook: Levy and Khinchin). Pieces cut finer with the pair averages kept become the Gaussian field, in which no swirl can be told from another. So a law in terms of "number of swirls" asks for the spikiness as an unknown of its own beside the pair averages, and has to say how it changes. A law that needs the number but takes it from a chosen piece has put a size in.

**4. By its own balance a gas of strangers in steady shear isn't sparse unless swirls turn fast compared with the shear.** (Scaling, not a proof.)
Swirls of size l and speed v fill a share f. Energy per volume ~ f v²; meetings per swirl ~ c f v/l; so loss ~ c f² v³/l. Shear S feeds a S f v². Balance: **f ~ (a/c) S l/v.** So the small number of such a gas is S l/v, the shear over the swirl's own turning, and it is an output. In the layer where production is loss, that ratio has order one.
The constants a and c aren't known. If c is large, f could be smallish, but then statement 1 asks for F far above 3, against what is seen for u.

**Together (my reading):** the plain gas is out for the swirls that carry the streamwise velocity; its weak form is version 2 again. It isn't excluded for v and w.

## 4. A road I went down and left
In a uniform gradient the total impulse of a compact swirl of any strength changes, at the moment it is compact, as dP/dt = -E P (E the strain, impulse taken over a sphere): exact, nonlinear action and viscosity included, growth at 45 degrees. I had this by hand before finding it in print. It isn't a law of flight: the swirl bends the mean flow's vorticity and leaves a wake that falls as 1/r⁴, so later the impulse depends on the wake as well. Shukhman and Levinski show this with the exact linear solution, which grows slower and lies flatter. **Trap for others:** one swirl in shear has no closed law for a few numbers, because the bent mean vorticity doesn't stay with it.

## 5. What next, and what would stop it (written before any work on it)
**Hint.** The two facts point the same way. u is less spiky than Gaussian, v and w more. u is largely fluid that has kept the momentum of the height it came from, and that can't exceed the range of U at hand; v and w are made by the swirls. And the wake in section 4 is just this carried momentum. So: **stirrers** (their v and w, perhaps a gas) and **carried momentum** (u, a response, no object of its own).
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
- By statement 2 the first effect of e on e, between strangers, is again fixed by pair averages.
- With the Hill estimate, a flatness of v between 3 and 4 means a filled share of 2 or more: swirls that carry v are crowded as well, if they are strangers at all.

### 5c. What is done for crowded molecules (hint; papers read in part)
The standard theory of dense liquids (mode coupling) closes the memory on products of pairs. Bouchaud, Cugliandolo, Kurchan & Mezard (cond-mat/9511042, abstract as given by a search) call it the same scheme as turbulence's direct interaction, so crowded leads to version 2's pairs. Its known fault is ours too: memory that never ends where the real liquid's does.
Janssen & Reichman (arXiv 1507.01947, pp. 1-3) put off the guess: a pair's memory is made of fours, theirs of sixes, and so on, "free of any fitting or rescaling parameters". Each step's kernel is a sum of squares. A step higher does better for hard balls, though "no small parameter exists in our approach". They keep "diagonal" groups only: each member is disturbed on its own.
**That last cut is not allowed for swirls** (by hand). Let a frozen random uniform velocity V carry a group with waves k_1..k_n. Exactly, the group's memory is <exp(-i V.(k_1+..+k_n) t)>, which is 1 for a trio that closes. If only squares of each member's own coupling are kept, the kernel holds the sum of |k_i|² instead of |sum k_i|², so the closed trio forgets. The signs between members are lost at every step, so **no number of steps mends it**; the cross terms between members disturbed by the same partner are needed on every rung. Also, their theory stands at thermal equilibrium, where the averages at one time are known; ours aren't.
*Not new for us:* our own ladder with cross terms is a yardstick, out of reach between walls (`push/rungs/page.md`).

**Where this field stands.** Sparse is excluded for u by measurement (and for v on the Hill estimate only); crowded leads to pairs. Needed is a third kind of simplicity: neither few meetings nor many weak ones. *Next to look at:* flights that end at a wall or by shear before any meeting is over, where births and flights would matter and meetings little; and what keeps swirls apart.

**Choices made so far, and what forces each:** Hill's vortex in the size estimate, nothing (an example; the sign in statement 1 doesn't need it). Independent places, the definition of "strangers". Sphere in section 4, nothing, which is one more reason to leave it.

## 6. Lab book entry
### Are swirls a gas of strangers? (Hallveig, 29 December 2026)
**Question.** Can an encounter law for swirls follow from the fluid equations with no relaxation time, and what small number allows it?
**Reasoning.** Meetings are exactly by pairs for any cut of the flow into pieces. Independent swirls give cumulants of one sign: kappa_4 = sum n u^4 >= 0. The brief meeting depends on pair averages alone. Balance: f ~ (a/c) S l/v.
**Outcome.** The small number would be the filled share, and it isn't small for swirls that carry u: they are less spiky than a Gaussian, which no gas of strangers can be. Weak meetings are version 2's exchange.
**Label.** HINT, one hand, unjudged.
**What broke.** "Swirls meet as strangers", for the streamwise velocity.
**What it taught.** Ask how spiky the velocity is before calling swirls independent. One number, the flatness, tells strangers from swirls that know of each other, and pair averages can't see it.
