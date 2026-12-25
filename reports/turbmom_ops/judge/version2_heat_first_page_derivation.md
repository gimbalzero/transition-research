JUDGE REPORT  mode=DERIVATION  item=pieces/heat/page.md + sound.md  commit=58b6821a

- Unknowns: SOUND WITH LIMITS
- 1 carrying: SOUND
- 2 one point: SOUND WITH LIMITS
- 3 uniform carrying: SOUND WITH LIMITS
- 4 swirl equations: SOUND WITH LIMITS ("nothing else" is false)
- 5 means: SOUND WITH LIMITS
- 6 wall heat: SOUND
- 7 volume flux: SOUND WITH LIMITS
- 8 divergence: SOUND WITH LIMITS
- 9 projection: SOUND WITH LIMITS
- "Three replacements", 7th form: UNSOUND
- "Three replacements", 8th form: UNSOUND
- sound.md: SOUND WITH LIMITS

**OVERALL: UNSOUND as a route into the forms.** The gas identities are right; the step to the forms silently drops density fluctuations and breaks uniform carrying.

FINDINGS
1. **decides. Not quadratic in the new variables.** With G = rho h uniform, e = chi/sqrt(HG): rho^(-1/2) = sqrt(H/G)[e/2 + sqrt(1+e²/4)] (checked symbolically). Carrying is by U + rho^(-1/2) w, so all powers of chi appear, also in the pressure term. R needs more than triple products. Both forms need a bilinear B, hence rho -> rho_mean(y), an assumption the closing sentence doesn't state. sound.md's own sizes for what is dropped: about 0.1 (Mach 1.5), 0.3 (Mach 3).
2. **decides. u -> w breaks uniform carrying twice.**
   - *Fading (7th, item 4; reused by the 8th):* for a = rho_mean^(1/2) u0, u0 uniform, the source of C is 2 u0 (rho_mean^(1/2))' d_x v_y, not zero. A uniform velocity fades swirls.
   - *Exchange:* with rho frozen at rho_mean(y), a force (1/2) v_y (ln rho_mean)' w0 is left over: 4, 10, 19% of the true carrying in my periodic test with rho_mean^(1/2) = exp(a sin y), a = 0.1, 0.3, 0.6. Writing the carrying on u'' restores invariance but loses energy conservation. The gas obeys demands 3 and 5 of pieces.md; with frozen density neither writing keeps both.
3. **decides. Replacements are missing:** the carrying velocity rho_mean^(-1/2) w; C and its inverse Laplacian with density; the chi row. Terms linear in chi or w are lost too: mu'(T) dU/dy (removed by "local mu(y)"), k'(T) dT/dy, friction heating by U' times swirl shear, rho^(-1/2) times the mean force.
4. **limits. 7 against 9.** div u = 0 with solid walls gives <v> = 0, and item 7 then gives zero turbulent heat flux. The divergence from conduction and friction heating carries the whole of it. It may be neglected for fluctuations, never in the mean.
5. **limits. Item 9.** Adjointness and orthogonality hold for any given density field. But div u = 0 with rho = rho_mean(y) isn't a state of the gas: by item 8 particles keep their density, so rho fluctuates wherever rho_mean varies. With the true density the projection depends on chi; with sound there is none.
6. **limits. Item 8.** Right, also against div(rho_mean u) = 0, for constant heat capacities and pressure uniform in space and steady. Otherwise -(1/(gamma p)) Dp/Dt is added.
7. **limits. Item 4.** Right for steady means. The driving force f acts on momentum, not enthalpy: a further difference.
8. **limits. Items 2, 5.** R gives the turbulent fluxes, but not <mu du/dy>, <k dT/dy> or the triple flux. With enthalpy, the leftover carriage is triple and *viscous*, not pressure. The plain mean is in R at uniform pressure: <u> = U + <w_x chi>/G (checked).
9. **limits. Unknowns.** Density follows from chi only at uniform *instantaneous* pressure; with sound, pressure is a fifth component. <w> and <chi> aren't zero, so R isn't a covariance about zero, as the forms assume.
10. **limits. Items 1, 3.** Item 1 is exact with sound (antisymmetric to 1e-17 with div u not zero). "The proof survives" holds for the 7th form only with bilinear B and a memory that doesn't mix w and chi; the 8th has no such proof. Item 3 holds for the gas equations, not the replaced forms.
11. **Item 6** holds for steady flow, fixed walls, uniform force per volume and equal walls, channel and pipe. A closed model returns it only if its mean energy equation is conservative and uses <u>, not U.
12. **sound.md.** The logged St 2 values reproduce; my separate integration gives -3.56% at m 0.25 (log -3.51). "Unconverged" is fairly reported.
    - limits: Mach range overstated. README_supchan has M_tau 0.065 to 0.079 and 0.11, not "0.08 to 0.1" and "0.11 to 0.2". By its own rule m is 0.08 to 0.20 and 0.14 to 0.28; largest changes 1.0 to 3.7% and 2.4 to 3.9%. The 5.5% (m 0.5) is outside the channel rows. The conclusion survives.
    - limits: "left out, declared" is honest for sound, incomplete overall: "heat is kept" is untrue of forms with rho_mean(y), which drop the larger density fluctuations.
    - minor: the Mach 1.5 limit isn't confirmed for CH15A (SPEC: an independent simulation differs by 3.1%).

MAY BE CLAIMED
- "For the full gas equations, carrying conserves the integrals of rho|u''|² and rho h''², sound included."
- "At uniform steady pressure, density follows from chi, <rho v h> = G<v>, and non-conducting particles move without divergence."
- "In steady flow under a uniform force per volume, q_w = tau_w times the plain bulk velocity, exactly."
- "Neglecting density fluctuations except in chi, pressure is an orthogonal projection on w and the exchange is quadratic. This is an approximation of relative order rho'/rho; its effect on C_f is unknown, and uniform carrying is no longer exact."
- "Sound is left out. A linear, inviscid estimate gives 1 to 4% of a swirl's stress at the channel rows, about at or above the limits."

MAY NOT BE CLAIMED
- "Density: exact and simple"; "one more component, nothing else" for the forms; "three replacements"; pieces.md's "takes over unchanged" and "sound included; pressure stays a projection" read together; that momentum and heat differ by "nothing else"; that heat is fully kept; 5.5% for the channel rows.

NOT CHECKED: sound log through verify_logs (script not in the checkout; plain grid rerun instead); the other two heat pages; the pipes' M_tau; effect of dropped terms on C_f.
Programs, same directory: a.py, b.py, c.py.
