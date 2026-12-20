# D88 prior art, stage BEFORE: why principle-c1 misses Superpipe friction

Written by the prior-art agent (turbmom-prior-art) at 8db6639 and stored by the D88 session; the agent had no
file tool, so its final report is pasted here. Nothing was changed except this header.

**Item:** "The principle-c1 Superpipe λ miss is a κ drift beyond the channel calibration range plus a facility offset."

## Already known?
Yes, in substance. That the Superpipe friction factor sits a few percent above the pipe DNS and other facilities, and
that a κ ≈ 0.385–0.40 friction law falls further below the Superpipe as Re rises, is published (Pirozzoli et al. 2021;
Furuichi et al. 2015). The split "offset + drift" restates their comparison.

## Published numbers, with sources

**1. Superpipe log-law constants**
- Zagarola & Smits (1998): κ 0.436 ± 0.002, B 6.15, B* 1.51; friction law 1/√λ = 1.884 log(Re_D√λ) − 0.331 (as
  quoted in McKeon et al. 2005, eqs. 1.12–1.13).
- McKeon et al. (2004), JFM 501 (read in full): κ 0.421 ± 0.002, B 5.60 ± 0.08, B* 1.20 ± 0.10 over
  600 < y⁺ < 0.12R⁺. **κ was fitted to the friction-factor data, not to the profiles** (their eq. 2.1, 310×10³ ≤ Re_D
  ≤ 13.6×10⁶). Roughness "would cause an apparent increase in the value of κ". B and B* drop above Re_D 13.6×10⁶,
  "may indicate the onset of roughness", within uncertainty.
- McKeon, Zagarola & Smits (2005) (read in full): 1/√λ = 1.930 log(Re_D√λ) − 0.537 (κ 0.421), within ±0.5% over
  310×10³–18×10⁶; with a viscous term κ 0.424; centreline velocity gives κ 0.422 ± 0.002. Data 2% above Prandtl at
  Re_D 1.8×10⁶, 3% at 4×10⁶. Points above Re_D 18×10⁶ excluded: fitted κ rises there, attributed to loss of hydraulic
  smoothness or, "more likely", the static-pressure correction extrapolated beyond its range; Shockling et al. put
  the roughness onset at Re_D 27×10⁶.
- Marusic, Monty, Hultmark & Smits (2013), JFM 716 R3 (read in full): Superpipe NSTAP at Re_τ 98,190, u_τ from the
  pressure drop: κ 0.391 ± 0.004, A 4.34; four facilities together κ 0.39, A 4.3 over 3Re_τ^½ < z⁺ < 0.15Re_τ; 0.421
  "probably exceeds these bounds"; the Pitot vs hot-wire difference is unresolved.
- Bailey et al. (2014), JFM 749 (abstract only): κ 0.40 ± 0.02 from five Superpipe data sets (Pitot, hot wire, NSTAP).
- Other flows: Lee & Moser (2015) channel 0.384; Nagib & Chauhan (2008, abstract) pipe ≈ 0.41, ZPG BL 0.384, channel
  ≈ 0.37 (unverified); Monkewitz (2017, abstract) universal inner κ ≈ 0.384 plus a pressure-gradient outer term;
  Luchini (2017) κ 0.392, B 4.50 plus a pressure-gradient term (g = 2 for a pipe).

**2. Other facilities**
- Hi-Reff (Furuichi, Terao, Wada & Tsuji, ETC15, read in full): water, D 387 and 100 mm, Re_D 7.7×10³–1.8×10⁷; bulk
  velocity from the national flow-rate standard (0.04–0.10%); λ uncertainty ≈ 0.9%. λ "approximately 3% lower than
  Prandtl equation and 6% lower than McKeon's at Re_D = 1.0×10⁷"; agree at lower Re. κ 0.385, B 4.59.
- CICLoPE: no friction table found; Pirozzoli et al. (2021) say CICLoPE and Hi-Reff "tend to fall short of" Prandtl.
- Swanson et al. (2002): not read; no signed difference.

**3. Pipe DNS against the Superpipe**
- Pirozzoli et al. (2021): DNS ≈ 2% below Prandtl, Superpipe ≈ 2% above; "DNS data tend to be more consistent with
  the CICLoPE and Hi-Reff data"; friction-law κ 0.387 ± 0.004.
- Yao, Rezaeiravesh, Schlatter & Hussain (2023) (read in full): DNS to Re_τ 5200, κ 0.399 ± 0.015 from friction,
  0.401 from the indicator function; "matches well" Furuichi, deviates from the Superpipe for Re_b > 2×10⁵.
- Agent's arithmetic from published laws (not a published figure): at Re_b 285,000 McKeon's law is +3.6% above
  Pirozzoli's DNS λ; at Re_D 10⁷ Pirozzoli's fitted law is −6.6% below McKeon's (matches Hi-Reff's −6%).

**4. Corrections and roughness**
- The McKeon & Smits (2002) static-pressure correction lowers λ by up to 1.6% vs ZS at Re_D 35×10⁶; the Pitot
  displacement correction is negligible for λ above Re_D 98×10³ (McKeon et al. 2005).
- Smooth Superpipe k_rms 0.15 µm (via Basse, arXiv:1612.08540; primary source not checked). Shockling, Allen &
  Smits (2006) is a different honed rough pipe (smooth up to k_s⁺ ≤ 3.5). Langelandsvik et al. (2008) is a commercial
  steel pipe (k_rms ≈ 5 µm). No source found for the 0.15 µm figure attributed to Langelandsvik.

**5. Superpipe bulk velocity**
- McKeon et al. (2005) §2: "To find the friction factor, the average velocity must first be found by integration
  across the pipe area", with Spalding's profile (κ 0.42, B 5.6) near the wall. So the Superpipe λ rests on the
  Pitot profile and the static-pressure correction; Hi-Reff meters the flow rate. ZS 1998 procedure not opened.

## Known failures and criticisms
The Superpipe κ 0.421–0.436 is disputed: Marusic et al. (2013) and Bailey et al. (2014) get 0.39–0.40 from the same
facility; Hi-Reff and DNS give friction-law κ 0.385–0.40; the Superpipe authors suspect the static-pressure
correction above Re_D 18×10⁶. Calling the high-Re part a "κ drift beyond the channel calibration range" assumes the
Superpipe is right; Hi-Reff and DNS point the other way (c1's 0.401 is close to Yao's 0.399).

## Untried (medium confidence)
No published comparison of a DNS-calibrated mixing-length or RANS rule against Superpipe, Hi-Reff and DNS together;
no published Superpipe λ recomputed from a metered flow rate.

## Rating
```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: standard
read_in_full: 5
nearest: Pirozzoli et al. 2021 JFM 926 A28 (Superpipe about +2% above Prandtl, DNS about −2%, κ 0.387, DNS agrees with Hi-Reff and CICLoPE) with Furuichi et al. 2015 (Hi-Reff 6% below McKeon at Re_D 1e7, κ 0.385)
difference: none in substance; the offset-plus-drift split applied to one DNS-calibrated mixing-length rule restates the published facility comparison
would_change: a published Superpipe λ from a metered flow rate that agrees with the Pitot-integrated λ would remove the facility-offset reading and move the high-Re part toward N2 (a κ question proper); a CICLoPE friction table above the DNS would do the same
```
