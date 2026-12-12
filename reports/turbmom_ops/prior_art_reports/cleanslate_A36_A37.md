Prior-art check at stage AFTER for items CS-A36 and CS-A37 (cleanslate line, ASSUMPTIONS.md amendment 3, dbc2c0e)

I could not read the file at that commit, so I rated the two statements as you gave them. Neither item has an earlier rating in `novelty.md`, so there is nothing to compare against. No earlier prior-art entry covers this ground.

**What I read**
- **In full:** Perot, B. and Moin, P. (1996). A new approach to turbulence modeling. CTR Proceedings of the Summer Program 1996, pp. 35-46. NTRS 19970014654, all 12 pages.
- **Nearly in full:** Sliwinski, L. and Rigas, G. (2023). Mean flow reconstruction of unsteady flows using physics-informed neural networks. Data-Centric Engineering 4, e4 (open access). I read pages e4-1 to e4-20; the conclusions and references were not read.
- **Through a summarising fetch, so partial:**
  - Patel, Mons, Marquet and Rigas, arXiv:2306.01065v2 (first ~100k characters).
  - Wu, Xiao, Sun and Wang 2019, JFM 869, 553-586 (arXiv:1803.05581 via ar5iv, first ~100k characters).
- **Abstract or landing page only (paywalled or blocked):** Foures et al. 2014; Brener et al. 2021; Franceschini, Sipp and Marquet 2020.
- **Search snippets only:** Cruz et al. 2019; Perot 1999; Park and Mani (arXiv:2108.10898).

---

## CS-A36: in parallel flow the mean profile fixes -u'v' exactly

**Already known?** Yes, in its parts.
- The channel balance -u'v' = u_tau^2(1 - y/h) - nu U' is textbook. Pope 2000, ch. 7, is cited from memory (unverified).
- Wu et al. 2019 use exactly this relation to compute the "true" Reynolds shear stress from the DNS mean profile (Table 1 caption). They also state that the error in the solved channel velocity "is an integration of Reynolds stress errors".
- Perot and Moin 1996, §2, state the normal-stress half exactly. With one inhomogeneous direction, the only turbulence quantity that acts on the mean velocity is psi_3 = R12. The normal stress, phi = R22, goes entirely into an effective pressure.
- Park and Mani (snippet only) report that the shear component is reproduced reasonably by local gradients while the other components are highly non-local.
- The temporal-flow version, -u'v' as an integral of dU/dt, is standard practice in temporal mixing-layer and jet DNS. That is from memory (unverified); I did not find a source stating it.

**In what form.** None of these sources states the conclusion in your words. That conclusion is that the closure question in parallel flow is which mean profile is selected, and that parallel data can refute "stress = function of the mean field" only through the normal stresses. Both follow by rearranging Perot and Moin's phi = R22, psi_3 = R12 together with the exact balance.

**Untried.** Only the wording. Confidence is medium.

```
NOVELTY
stage: after
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Perot and Moin 1996 CTR Summer Program pp. 35-46 (single inhomogeneous direction: psi_3 = R12 alone acts on the mean, phi = R22 absorbed in pressure) with the exact channel balance used to get -u'v' from the mean in Wu et al. 2019 JFM 869
difference: the explicit statement that a mean-to-stress map exists trivially on realised parallel states and only normal stresses can refute it; equivalent after rearrangement
would_change: a source stating the "selection, not existence" conclusion in words (to N0); none found that would raise it
```

---

## CS-A37: in steady 2-D mean flow, one scalar field of the Reynolds stress is left free

**Already known?** Yes, in two equivalent forms.

1. **Perot and Moin 1996 (read in full).**
   - The averaged equations "only require the divergence of the Reynolds stress tensor, hence the Reynolds stress tensor carries twice as much information as required by the mean flow".
   - They split the Reynolds force by Helmholtz decomposition, f = grad phi + curl psi. The phi part is absorbed into an effective pressure P_mean = p + phi. They note that the choice of gauge for psi "does not affect how psi influences the mean flow".
   - For 2-D mean flows only psi_3 is non-zero, with eq. (7): Lap psi_3 = R12,22 - R12,11 + (R11 - R22),12.
   - So the mean flow fixes one scalar combination of the two anisotropic fields, R12 and R11 - R22. Two fields minus one constraint leaves one free field, which is the count in CS-A37.
   - They do not write the words "one free scalar". The count follows by subtraction.

2. **Sliwinski and Rigas 2023 (read nearly in full).**
   - With the mean velocity fully known, continuity holds and "the system [is left] with four unknown fields for two equations": p and the three stresses.
   - In the forcing form (after Foures et al. 2014), the solenoidal forcing and the combined field (p - phi) are determinate, and p cannot be separated from phi.
   - Merging the isotropic part into p gives your 3 unknowns against 2 equations.

3. **Patel et al. (partial read).** They write "infinite solutions to the forcing" and give unknown counts in 2-D. They attribute the non-uniqueness to Foures et al. 2014. I could not read Foures et al. directly; their statement that only the solenoidal part is recovered is taken secondhand from Sliwinski and Rigas.

**Not found:** an explicit sentence of the form "exactly one scalar field is undetermined in 2-D". This is the case for Cruz et al. 2019 and Brener et al. 2021 (not read), and for Symon et al. 2017 (not reached).

**Known criticisms.** Wu et al. 2019 and Brener et al. 2021 address the forward problem: the RANS equations are ill-conditioned with respect to errors in the stress. They do not dispute the count.

**Untried.** Nothing material. Confidence is medium-high.

```
NOVELTY
stage: after
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Perot and Moin 1996 CTR Summer Program eq. (7) (2-D: only psi_3, with Lap psi_3 = R12,22 - R12,11 + (R11-R22),12, acts on the mean flow); Sliwinski and Rigas 2023 DCE 4 e4 ("four unknown fields for two equations")
difference: the explicit count "one free scalar field" after absorbing the isotropic part into pressure; equivalent after rearrangement
would_change: Foures et al. 2014 or Perot 1999 Phys. Fluids 11 stating the one-scalar count verbatim (to N0); nothing found that would raise it
```

**Depth.** Both items are rated at shallow depth: only one source was read fully, with a second nearly complete, short of the three that standard depth requires. Their N1 ratings stay within that limit.

---

## Sources
- Perot and Moin 1996: https://ntrs.nasa.gov/citations/19970014654
- Sliwinski and Rigas 2023: https://doi.org/10.1017/dce.2022.37
- Patel, Mons, Marquet and Rigas (2024 preprint): https://arxiv.org/abs/2306.01065
- Wu, Xiao, Sun and Wang 2019, JFM 869, 553-586: https://arxiv.org/abs/1803.05581
- Foures, Dovetta, Sipp and Schmid 2014, JFM 759, 404-431, doi 10.1017/jfm.2014.566 (record hal-01117094; HAL access was blocked)
- Brener, Cruz, Thompson and Anjos 2021, JFM 915, A110, doi 10.1017/jfm.2021.148
- Cruz, Thompson, Sampaio and Bacchi 2019, Computers & Fluids 192, 104258 (from reference lists)
- Perot 1999, Phys. Fluids 11(9), 2645-2656 (abstract)
- Franceschini, Sipp and Marquet 2020, Phys. Rev. Fluids 5, 094603: https://arxiv.org/abs/2006.12151
- Park and Mani: https://arxiv.org/abs/2108.10898. Authors are from a search snippet; JFM 2024 venue unverified.
- Symon, Dovetta, McKeon, Sipp and Schmid 2017 (airfoil PIV assimilation): not reached. I believe it is in Exp. Fluids 58 (unverified).

## Papers to register
```
| PerotMoin1996 | Perot, B. & Moin, P. (1996). A new approach to turbulence modeling. CTR Proc. Summer Program 1996, 35-46 | https://ntrs.nasa.gov/citations/19970014654 | prior_art (CS-A36, CS-A37): read in full | open (upload) |
| Perot1999 | Perot, J. B. (1999). Turbulence modeling using body force potentials. Phys. Fluids 11(9), 2645-2656 | doi? | prior_art (CS-A37): abstract only | wanted |
| SliwinskiRigas2023 | Sliwinski, L. & Rigas, G. (2023). Mean flow reconstruction of unsteady flows using physics-informed neural networks. Data-Centric Eng. 4, e4 | 10.1017/dce.2022.37 | prior_art (CS-A37): read pp. e4-1 to e4-20 | open (upload) |
| Patel2024PINN | Patel, Y., Mons, V., Marquet, O. & Rigas, G. Turbulence model augmented physics informed neural networks for mean flow reconstruction (preprint) | https://arxiv.org/abs/2306.01065 | prior_art (CS-A37): partial | open (upload) |
| Foures2014 | Foures, D. P. G., Dovetta, N., Sipp, D. & Schmid, P. J. (2014). A data-assimilation method for RANS-driven mean flow reconstruction. J. Fluid Mech. 759, 404-431 | 10.1017/jfm.2014.566; hal-01117094 | prior_art (CS-A37): abstract only | wanted |
| WuXiaoSunWang2019 | Wu, J.-L., Xiao, H., Sun, R. & Wang, Q. (2019). RANS equations with explicit data-driven Reynolds stress closure can be ill-conditioned. J. Fluid Mech. 869, 553-586 | https://arxiv.org/abs/1803.05581 | prior_art (CS-A36): partial | open (upload) |
| Brener2021 | Brener, B. P., Cruz, M. A., Thompson, R. L. & Anjos, R. P. (2021). Conditioning and accurate solutions of RANS equations with data-driven turbulence closures. J. Fluid Mech. 915, A110 | 10.1017/jfm.2021.148 | prior_art (CS-A37): abstract only | wanted |
| Cruz2019 | Cruz, M. A., Thompson, R. L., Sampaio, L. E. B. & Bacchi, R. D. A. (2019). The use of the Reynolds force vector in a physics informed machine learning approach for predictive turbulence modeling. Comput. Fluids 192, 104258 | doi? | prior_art (CS-A37): cited secondhand | wanted |
| Franceschini2020 | Franceschini, L., Sipp, D. & Marquet, O. (2020). Mean-flow data assimilation based on minimal correction of turbulence models. Phys. Rev. Fluids 5, 094603 | https://arxiv.org/abs/2006.12151 | prior_art (CS-A37): abstract only | open (upload) |
```
The existing row `Anon2021EVop` (arXiv:2108.10898) can now carry authors "Park, H. J. & Mani, A." from a search snippet. Their initials and the JFM 2024 venue are unverified.
