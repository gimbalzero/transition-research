JUDGE REPORT  mode=DERIVATION  item=pieces/heat/both_demands.md  commit=0083809d

- Section 1: SOUND WITH LIMITS (right for rho^n u with the true density; hides one escape)
- Section 2: UNSOUND as a list of what is kept, dropped and paid (the identity for D is right)
- Section 3: SOUND WITH LIMITS (marks met as fixed; sizes D only)
- Proposed demand 3: NOT GRANTED AS WORDED; narrower wording below, under conditions

**OVERALL: UNSOUND.** D is right for carrying alone. It isn't all the energy the form makes, and nothing then bounds the energy.

FINDINGS
1. **decides. Kept terms make energy outside D.** "h' times the pressure the mean flow makes with a swirl" is a product of two, so it is in the exchange. Its work, -(1/H)<h' u.grad p>, is in general not zero, not in D, not sized.
2. **decides. No energy bound is left.** Exchange alone, inviscid, div u = 0, fixed rho_m = exp(a cos y), 64 modes, periodic box, two starts, energy 1 at first:
   - a = 0: stays 1.
   - a = 0.5: 10^4 by time 71 and 98 (finer grid, half step: also runs away).
   - a = 0.25: 13 to 18 by time 240 to 300.
   - From Gaussian equipartition the energy made is positive on average: 0.031 ± 0.001 and 0.0085 ± 0.0005.

   Viscosity and a cascade may hold it; that isn't shown. A small box is no channel.
3. **decides. Finding 4 of the ruling isn't handled.** Solid walls are fine for D. But <v> = turbulent heat flux/G isn't zero, and carrying by it makes (1/2) integral of (rho_m <v>)' <|u|²>. The gas cancels this through <rho'v><|u|²>, a product of two averages, not a triple. With the page's own density estimate, over production:

   | | <v> term, net | not cancelled | D, net | not cancelled |
   |---|---|---|---|---|
   | Mach 1.5 | +0.1% | 0.7% | -0.1% | 0.5 to 0.7% |
   | Mach 3 | +0.5 to 0.6% | 1.9 to 2.1% | -0.1 to -0.3% | 1.2 to 1.4% |

   The fluctuating divergence adds (1/2)<rho_m |u|² div u'>, unsized.
4. **decides. Momentum has the same defect, unmentioned.** Carrying makes momentum: integral of rho_m'<uv> = 0.08 to 0.13 tau_w (Mach 1.5), 0.17 to 0.29 (Mach 3). The gas balances it partly through <h' grad p>, whose swirl-made part is dropped. If the mean equation is the average of the plain equation, the total stress, from which C_f is read, isn't guaranteed. The page doesn't say which mean equation it uses.
5. **limits. The escape.** Plain u, weight rho_m(y) and div(rho_m u) = 0 meet (a), (b) and (c): energy made 7e-15, wall-parallel uniform motion exact, pressure an orthogonal projection. The price is a wrong divergence (first page, item 8). The conflict needs the right divergence as a further demand; section 1 doesn't say so.
6. **limits. Lists.** h' times fluctuating friction is a product of two, not three. mu'(T)h'U' and k'(T)h'H' are in neither list.
7. **limits. rho_m = G/H isn't the mean density** G<1/h>; they differ at second order. "rho_mean" in the proposal is ambiguous.
8. **limits. Positivity** is claimed in the answer and "checked for neither form" at the end.
9. **limits. Cancelling.** The marks fixed the net value, so they are met. But at Mach 3, D is +0.5 to 0.7% near the wall and -0.7 to -0.8% further out. The uncancelled totals are also below 1 and 2.3%, but those are limits on C_f, not on energy.
10. **limits. "Better bargain"** sets a net global 0.3% against a local 7 to 18%. Like with like, D is 3 to 8% locally.
11. **minor.** Constant-density profiles in local units and Prandtl number 1 are used. Marks and result are 70 seconds apart: order right, blindness not shown.

Rederived and right: 1/rho = h/G (constant heat capacities, uniform pressure); uniform motion; orthogonal projection; D for div u = 0; its origin.

NON-NEGATIVITY survives without energy conservation if R is the average of an actual random motion of (u, h), **as long as that motion stays finite**. The 7th form's construction allows this for any product of two, but its energy proof then gives D, not zero, and finiteness is no longer assured. Separate memories for u and h need a new proof. The 8th has none.

WORDING THAT MAY BE USED
"For varying density, *carrying of swirls by swirls* with div u = 0 makes no energy, in the weight rho_m = G/H(y), except D = (1/2) integral of rho_m' <v|u|²>, with the form's own triple correlation. Every other energy source in the exchange is listed and sized."

TO BE SHOWN BEFORE A FREEZE
1. The written exchange, its energy closing on D plus named terms.
2. <v> and the divergence, in means and fluctuations.
3. A mean equation returning the linear total stress and q_w = tau_w times bulk velocity.
4. R non-negative, energy bounded with viscosity and walls.
5. D from the form's own triples, by layer, and its effect on C_f.
6. Constant density gives demand 3 back exactly.

MAY BE CLAIMED
- "No rho^n u with the true density has both a square energy and a linear divergence condition."
- "Estimated from constant-density data, D is 0.1 to 0.3% of production net, up to 1.4% uncancelled, up to 8% locally."

MAY NOT BE CLAIMED
"Gives up exact energy by a known amount D"; "keeps positivity"; "no form keeps both"; "better bargain"; any smallness for C_f.

NOT CHECKED
Size of finding 1; finding 2 with walls or viscosity; C_f; `verify_logs.py` (script rerun by hand on extracted files: identical to the log).
Programs, same directory: size.py, ident.py, run.py, run2.py, run3.py.
