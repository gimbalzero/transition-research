# Prior art: D70/D69 history variable, Johnson–King and lag models (BEFORE, commit ad04f18), stored verbatim

PRIOR ART, D70/D69 history variable (stage BEFORE, commit ad04f18). Read in full: Johnson & King TM-86826 (11 pp.); Schlatter, Vinuesa, Bobke & Örlü 2018 (arXiv); Baldwin & Rose 1975, pp. 401–412. Also read: Coleman, Rumsey & Spalart 2018 §4 (pp. 58–63); Vinuesa 2017, through a summary tool. This does not repeat `d70_apg_inner_length_history_before.md`.

**1. What Johnson–King lags, and the sign**
- **Variable.** The lagged quantity is τ_m = −u′v′ at its maximum, carried along the path of maximum TKE (TM eq. 4). Its ODE is Ū_m dτ_m/dx = (a₁/L_m)τ_m[√τ_eq,m − √τ_m] − a₁𝒟_m. Here a₁ = −u′v′_m/k_m, "assumed constant", and τ_eq comes from eqs. 1–3 with σ = 1. The constant values (a₁ = 0.25, σ limits) are not in the TM; they come from Rumsey & Vatsa.
- **Blend.** ν_t = ν_to(1 − exp(−ν_ti/ν_to)), with ν_ti = D²·0.4y·√τ_m. The history enters through σ(x) in ν_to and through √τ_m in ν_ti.
- **Validation.** "All of the test cases to be presented have some separated flow" (p. 3). The TM has no validation on attached APG flows that stay far from separation.
- **Sign.** The TM says the equilibrium models "predicted more rapid rises in the Reynolds shear stresses at the shock" (p. 5). So on a rising APG, JK gives τ_m below its equilibrium value. My inference, not stated in the TM: a lower √τ_m lowers ν_ti, and σ < 1 lowers ν_to, so JK should lower C_f early on the ramp. That is the same direction as the deficit here, so it would make it larger.
- **Inner length.** JK themselves found the inner length after reattachment closer to 0.8y than 0.4y (p. 7).

**2. Other history and lag models**
- **Shang–Hankey relaxation** (in Baldwin & Rose 1975, eq. 10): ρε = (ρε)₀ + [(ρε)_eq − (ρε)₀](1 − exp(−α(x − x₀)/δ₀)), with α = 1/10, so a relaxation length of about 10δ₀. Rose & Johnson give α between 1/5 and 1/15. Baldwin & Rose relax only when ε_eq > ε₀ and use α = 1/5. Same sign as JK: "upstream near separation ρε is lower than the baseline" (p. 408). The formulation was tuned on shock-separated flow.
- **Olsen & Coakley 2001 lag model.** ν_t relaxes along streamlines toward its k-ω value, with a₀ = 0.35. A later paper calls that constant "ad hoc and not supported by theory" (search snippet). lagRST (Lillard 2012) is already registered.
- **Green, Weeks & Brooman 1973 lag-entrainment.** Not found; from memory, unverified.
- **SST stress limiter.** From memory, unverified: it caps the stress at a₁k, which is the same sign as JK.
- **Horstman.** Only Horstman & Johnson 1984 (AIAA J 22, 1001) was located, as a citation.
- **Not re-searched:** Bradshaw–Ferriss–Atwell, Perry–Schofield and Lag-EB are already in the register.
- **Coleman, Rumsey & Spalart 2018 §4.** Eight RANS models gave C_f "slightly low" in the ZPG entry. They put this down to low Re (Re_θ about 1500) and alleviated it with low-Re SA (C_w2 = 1.0). That fix made the bubble worse (p. 63). Under APG, SA, SST and RST separate "somewhat early" (C_f too low ahead of separation), consistent with Yorke & Coleman 2004 and Sciberras & Coleman 2007. They note that "a large number of models … can err in the same manner".
- **Nearest published history variable whose sign matches:** Vinuesa et al. 2017. Their accumulated β̄(Re_θ) is the average of β up to that Re_θ and replaces the local β in a C_f correlation. Where β is rising, β̄ < β. It is a correlation, not a closure. A 2025 arXiv paper (search snippet) says β̄ misses the delayed response.

**3. Is the early-ramp LES itself out of equilibrium? Yes, partly published.**
- Schlatter et al. 2018: β is constant only for x 500–2300 (b1) and x ≳ 1000 (b2). Profiles below x = 500 are marked "non-constant β". Forgetting the initial development takes x/δ₀* ≈ 500, about 6.5 δ₉₉.
- Vinuesa 2017 analyses the Bobke cases only from Re_θ ≈ 1470–1750, without saying why. It cites ZPG convergence only for Re_θ > 2000, with a trip at Re_θ < 300.
- The LES under-resolves the buffer layer: the inner peak is attenuated by about 4% (Eitel-Amor 2014, cited by Schlatter et al.).
- Rkein 2023: HAL access was blocked, not read.

**Untried (medium-low confidence):** no published history variable was found that raises an algebraic closure's C_f above equilibrium at APG onset. No published RANS test against the Bobke early ramp was found.

**Papers to register:** SchlatterVinuesaBobkeOrlu2018 (arXiv:1812.03676, read in full); Vinuesa2017FTC (10.1007/s10494-017-9845-7, via summary tool); BaldwinRose1975 (NASA SP-347, 401-417, pp. 401-412 read); ShangHankey1975 (AIAA 75-4, via BaldwinRose1975); OlsenLillardCoakley2005 (NTRS 20050182786, abstract); GreenWeeksBrooman1973 (ARC R&M 3791, unverified, not found). Updates: Coleman2018 §4 pp. 58–63 read; JohnsonKing1985TM read in full.

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: standard
read_in_full: 3
nearest: Johnson & King 1985 (lagged tau_max entering the inner nu_t via sqrt(tau_m), and sigma(x) in the outer); Vinuesa et al. 2017 (accumulated beta-bar replacing local beta)
difference: Z sets the inner-length target with the sign of raising early-ramp C_f; the JK, Shang-Hankey and SST lags act the other way, and beta-bar is a correlation, not a closure
would_change: a published closure that uses beta-bar or dbeta/dx to raise algebraic C_f at APG onset (toward N0); evidence that the Bobke x=600 state is trip-dominated (makes the item moot, not novel)
```
**Rating.** The central claim, a history state variable added to an algebraic stress-length rule for APG, is N1: it is Johnson–King and Shang–Hankey. The sign-matched variant entering the target is N2: its parts are β̄ (Vinuesa 2017) and the hysteresis in Coleman 2018. The direction of the JK sign (lower C_f on a rising ramp) is my inference from the published equations; the TM states it only for the stress.
