# Lines: does the ceiling G R(s) G^H <= R(t) - B(t,s) end the memory, and does it bite too early? (Ingeburg, examiner, mode LINE; written before any program of mine was run)
Read at ac7ac1e2. Idea: push/memory-that-ends, candidate 2, form 2b.

## 0. On paper first
**Can B be written without a choice? No, not from the page alone.** The page fixes: births per partner, net = (what is sent) - (what is taken), positive part of a Hermitian matrix. Left open:
| Open point | Taken here | Why, and the other reading |
|---|---|---|
| One partner = one trio {k,p,q}? | yes: X_kpq = Y_kpq + Y_kpq^H, both orders | the trio's net needs no splitting. Grouping q with -q needs the "sent" term shared between p and q: a further choice, so not run |
| Trios: how old? | **V**: full (trio integral over all past), births F' the same at every age | **J**: only trios built since s, F'(c) = sum [int_0^c trio]_+, B = int G(a-c) F'(c) G(a-c)^H dc. "Since s" fits both; at a round start they are one and the same |
| Made-up state without balance | V, J need only R and G: defined (V implicitly: F' depends on G; iterate) | **S**: births = what the state itself needs, [-(L R + R L^H)]_+, whole wave at once. Fair for the words "what the losses need", but it isn't "per partner" |
| Positive part: which size? | energy (eigenvalues of X) | **W**: in the measure R (X seen from R^-1/2). The positive part of a Hermitian matrix is unique and defined in each, but the two differ unless R is round. Checked on one cell |
| "Still there" | carried by the same G | no other sensible reading |
**Slow carrying.** A uniform speed (p = 0 limit) gives X = 0 exactly. A slow partner of wave q: X is of order k²V² (q/k) R, while the loss on paths is of order k²V² (q/k)². So per trio carrying isn't counted at q = 0 but counts by one power too much as q/k -> 0.
**By hand, known before computing (so no test):**
1. *An end is built in for V if F' > 0.* dB/da = G F' G^H and B <= R for ever, so int G F' G^H da <= R. If F' >= 2 lam R: int G R G^H da <= R/(2 lam), and the ceiling can always be met. What isn't known: whether F' reaches every direction, and how fast. A direction from which every partner only takes has F' = 0; there it is the old cap.
2. *V can't be idle at short age in a steady flow.* G R G^H = R - a N + O(a²), N = sum X = what the balance asks; the ceiling is R - a F'. F' - N = sum of the parts [X]_- >= 0. So V acts from age 0 wherever one partner takes net, as a rate at age zero, which the exact path answer hasn't (viscosity apart). How much that changes is open.
3. *Round start:* both sides move at t². Idle if rho = sum [X']_- / (2 sigma r) <= 1 (X' = dX/dt at the start, sigma t = exact unsheared rate, r = energy per direction), viscosity and linear shear cancel. If rho <= 1 the ceiling stays idle through S t³; if rho > 1 the t² number itself becomes rho sigma instead of sigma. The size of rho I don't know; from the scaling above I expect it to grow for partners much larger than the swirl.

## 1. Does it end?
**Objects.** Isentraud's nets N1, N2, state II (main) and I, R and U held, guests, 3+3 motions; true wall pressure in h (main), net's leftover (beside). nu = .02, .002, .0002, R always made at .02. Last ages 24, 48, 96, step .125; half step on every cell that decides. Kernels: *linear motion + h* (all cells); *full kernel* (N1 II at the three nu, readings J and V, step .25 to age 96 and .125 to 48; N2 if time allows). Leftover: N1 and N2 II.
**Read.** c24 = |Y(48)-Y(24)|/|Y(96)|, c48 = |Y(96)-Y(48)|/|Y(96)|; survivors e_k = tr(G R G^H)/tr R by wave, at 24, 48, 96.
- **ENDS:** c48 <= .05 and c48 <= c24/2 (dropped if both <= .005); *and* every wave e_k(96) <= e_k(48)/2 or <= .001.
- **DOESN'T END:** c48 > .05; or a wave with e_k(96) > .01 and e_k(96) > .8 e_k(48). Same finding at half step.
- Anything else: decides nothing. V whose births don't settle in iteration (change > 1% after 30 rounds): decides nothing, said so.
- *Ill defined:* if R - B gets an eigenvalue below -1% of the largest of R for more than one step, the reading has no meaning there; the cell is marked.
**Verdict per reading and kernel:** passes if all state II cells (both nets, three nu) end. Form dead on this count if at one nu both nets don't end (full kernel, if only N1 is run: N1 at two nu). Else no decision.
**Controls.** *Must pass:* nu = .5, old cap and each reading (viscosity ends it). *Must fail:* the old cap, N1 II, nu .002, true pressure, linear + h; it must also give the printed .161 and .312 at last age 24 within .01. If either goes wrong the test is void.
**Would it kill a working model?** Exponential memory: e falls by far more than 2. A tail 1/a in G: e falls by 4, passes. 1c with its square h passes by its printed numbers (I run it on one cell).

## 2. Does it bite too early?
**2a Round start, weak shear.** rho(k) on three made-up spectra: E1 p^4/(1+p²)^(17/6) exp(-.05p) (the one of shear-exact), E2 the same with exp(-.2p), E3 p^4 exp(-2p²); k = .5 to 16 (E3: to 3).
- *Idle:* rho <= .95 at all these k. *Bites:* rho >= 1.05 at a k holding a share of the energy or of the squared slopes that isn't small (k E or k³ E >= 10% of its own maximum) in at least two spectra. Else: no decision.
- If it bites: the exact numbers sigma, and A, B, C over sigma of S t³, against those under the ceiling, spectrum E1, k = 2, 4, 8.
- Also printed: rho from a shell of partners p = xk alone, x -> 0 (does carrying count?).
**2b Steady, no shear, high Reynolds number.** Inertial range E = K eps^(2/3) k^(-5/3), scalar memory with h (the known published theory, Kaneda 1986, K about 1.72, which I must meet within 2% without ceiling, else void); then with V and with J. *Idle:* K moves <= 2%. *Bites:* K moves >= 10% or the memory's integral moves >= 10%. Between: no decision. For V the rate at age zero over the inverse lifetime is printed.
- *Would it kill a working model?* A rate at age zero alone would condemn EDQNM, which works; so that fact counts only against the sentence "exact at short age", and the size decides.
**Verdict:** the claim "right at short age because idle" fails for a reading if 2a or 2b bites. 

## 3. Together
A reading is ALIVE if it ends and doesn't bite; FORM DEAD if it doesn't end or bites; NO DECISION else. The idea: ALIVE if one reading is alive; CORE DEAD only if an exact result contradicts "what strangers brought can't be memory" itself; else PARKED, with what is missing. All of 1 rests on made-up states: a failure there hits the form, not the core.
**Checks before reading:** trio energy sum and homogeneous sigma against the judged .3333 (p = k); 1 against the printed old-cap numbers; discretisation: two resolutions within 2%.
