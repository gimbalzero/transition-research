Prior-art check, stage AFTER, items CS-A18 and CS-A22 (cleanslate line)

The file `reports/turbmom_ops/lines/cleanslate/ASSUMPTIONS.md` is not in my working tree (that directory holds only CHARTER.md and STATE.md), and I had no shell to run `git show` on 78f1af7. I rated the statements as you wrote them. Neither item has an earlier entry in `novelty.md` or `prior_art.md`, so there is no BEFORE rating to compare against.

**What I read.** Nothing in full. I got two pages through a summarising fetch tool, so they count as partial reads:
- Monkewitz and Nagib, arXiv:2303.08071.
- Labarre et al. 2025, arXiv:2501.03706.

Everything else comes from search snippets or memory, and is marked as such. Depth is shallow for both items.

---

## CS-A18: a closure -u'v' = f(y, |dU/dy|, nu) cannot hold across a whole channel

**Already known?** Yes, in substance. The standard objection to the mixing length is that nu_t = l^2|dU/dy| is zero where dU/dy = 0, at a channel or pipe centreline or a jet axis. DNS shows nu_t is finite there. The textbook statements are unverified (memory): Pope 2000, the mixing-length section in ch. 10; Wilcox, ch. 3; Hinze 1975. What I did verify:
- Xu and Xu 2026, arXiv:2604.09454 (a search snippet, and read in full for the earlier R61 report) reports that the DNS-inferred nu_t in closed channel and pipe stays "quasi-finite" near the centreline.
- arXiv:2108.10898 (snippet) measures a nonzero eddy viscosity at the channel centreline.

**In what form.** The published statement covers the l_m^2|dU/dy| family. The item extends it to any function F of zeta = y^2|dU/dy|/nu. The extension is a one-line Buckingham-Pi step with the same contradiction behind it: zeta goes to 0 at both the wall and the centre plane. I did not find it written in this two-valued form. I would call it a rearrangement, not new content.

**Known fixes.** Outer-layer models carry an extra outer length or velocity scale: Cebeci-Smith, Baldwin-Lomax, and the Reichardt pipe nu_t(r) (from memory, unverified). Labarre et al. 2025 use a geometric mixing length but keep the l_m^2|du/dy| stress, so they inherit the zero at the centreline; they do not state this.

**Untried.** Only the exact Pi-group wording. Confidence is medium.

```
NOVELTY
stage: after
rating: N1
confidence: medium
depth: shallow
read_in_full: 0
nearest: textbook objection that mixing-length nu_t = l^2|dU/dy| vanishes at a velocity maximum / channel centreline (Pope 2000 ch. 10, Wilcox; unverified wording), DNS finite centreline nu_t (Xu and Xu 2026 arXiv:2604.09454)
difference: generalised from l^2|dU/dy| to any F(y^2|dU/dy|/nu) by dimensional analysis; equivalent after rearrangement
would_change: a source stating the Pi-group two-valuedness explicitly (to N0); none found that would raise it
```

---

## CS-A22: inner scaling of the total stress fails at fixed y+ by exactly y+/Re_tau

**Already known?** Yes, as stated. tau+ = 1 - y+/Re_tau is the exact mean-momentum balance for fully developed channel flow (Pope 2000, ch. 7, from memory; it is also written out in arXiv:2605.22107, seen in a snippet).

Its role as the O(Re_tau^-1) correction to the inner expansion is published:
- Yajnik 1970, and Afzal and Yajnik 1973, J. Fluid Mech. 61(1), 23-31. These are higher-order matched expansions for pipe and channel.
- Monkewitz and Nagib 2023, arXiv:2303.08071 (partial read). They carry the inner expansion to O(Re_tau^-1), including a linear term S0 y+/Re_tau.
- Luchini 2017, Phys. Rev. Lett. 118, 224501 (cited by Monkewitz and Nagib; not read). He argues that S0 is proportional to the pressure gradient. Monkewitz and Nagib criticise his dimensional analysis as "unnecessarily constrained".

**Known criticisms.** These concern the size and universality of S0, not the exact stress balance. The size of the term y+/Re_tau is exact.

**Untried.** Nothing. Confidence is high.

```
NOVELTY
stage: after
rating: N0
confidence: high
depth: shallow
read_in_full: 0
nearest: exact channel balance tau+ = 1 - y+/Re_tau (Pope 2000 ch. 7, unverified) as the O(Re_tau^-1) inner correction in Afzal and Yajnik 1973 JFM 61 and Monkewitz and Nagib 2023 arXiv:2303.08071
difference: none
would_change: nothing plausible; it is an exact textbook identity
```

---

## Sources
- Monkewitz, P. A. and Nagib, H. M. (2023). The hunt for the Kármán "constant" revisited. https://arxiv.org/abs/2303.08071. I believe the venue is J. Fluid Mech. 967 A15 (unverified).
- Afzal, N. and Yajnik, K. (1973). Analysis of turbulent pipe and channel flows at moderately large Reynolds number. J. Fluid Mech. 61(1), 23-31. Taken from the Monkewitz and Nagib reference list; not read.
- Luchini, P. (2017). Universality of the turbulent velocity profile. Phys. Rev. Lett. 118, 224501. Not read.
- Xu and Xu (2026). Revisit eddy viscosity in pressure-driven wall turbulence at high Reynolds number. https://arxiv.org/abs/2604.09454
- Labarre, V. et al. (2025). A mixing length model for arbitrary geometry: the case of parallel flows. EPL. https://arxiv.org/abs/2501.03706
- Direct calculation of the eddy viscosity operator in turbulent channel flow at Re_tau = 180. https://arxiv.org/abs/2108.10898 (snippet only; authors not checked).
- Full turbulence simulation of channel flow at Re_tau ≈ 1000. https://arxiv.org/abs/2605.22107 (snippet only).

## Papers to register
`papers.md` already has a placeholder row "Luchini2017 | Luchini (2017), pipe/channel outer wake. details? | doi?". Change it to the citation above, with venue Phys. Rev. Lett. 118, 224501.

New rows:
```
| MonkewitzNagib2023 | Monkewitz, P. A. & Nagib, H. M. (2023). The hunt for the Kármán "constant" revisited (venue unverified; JFM 967 A15 from memory) | https://arxiv.org/abs/2303.08071 | prior_art (CS-A22): partial read | open (upload) |
| AfzalYajnik1973 | Afzal, N. & Yajnik, K. (1973). Analysis of turbulent pipe and channel flows at moderately large Reynolds number. J. Fluid Mech. 61(1), 23-31 | doi? | prior_art (CS-A22): cited secondhand | wanted |
| Anon2021EVop | Direct calculation of the eddy viscosity operator in turbulent channel flow at Re_tau=180 (authors not checked) | https://arxiv.org/abs/2108.10898 | prior_art (CS-A18): snippet only | open (upload) |
```
