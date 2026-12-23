# SSG/LRR-omega free shear: the altered model, for studying jets and the plane wake without touching a row

Fixed here before the first solve with it; never changed to make an answer look like anything.

The **altered model** is SSG/LRR-omega as on `baseline_rsm.md` with F1 = 0 (free shear) and two outer constants each 20 %
larger than published:

| constant | published | altered |
|---|---|---|
| diffusion coefficient D (the simple gradient-diffusion coefficient of the stresses, (mu + D rho k/(C_mu omega) ...)) | 0.22 | 0.264 |
| omega destruction beta_2 | 0.0828 | 0.09936 |

Every other constant and term is as published. It has the same structure of equations, so grid convergence, cold starts
and the two starts can be studied on the plane jet, round jet and plane wake; its numbers say nothing about a scored
value. **The published constants are never run on those three flows.**

Requirement for every solver of free shear here: omega and each normal stress (so k) stay positive at every node of
every state it accepts or uses as a check, shown in its log.
