# Pushes added up birth by birth: form C (Ada)
**JUDGED (Hildeburg, [report](../../judge/push_birth_by_birth_derivation.md), whose wordings bind): unsound as worded, not to be frozen; the form is out.**
Lines: [lines.md](lines.md). `birth2` (100 nets), `many` (many partners), `birth` (weak exchange, first stepper); they stand beside `acc`, `nets`, `exact` of rival 10 and `base`, `size` of `../edge-of-the-possible/` (`edge2` = `base` + loop).

### Pushes added up birth by birth: form C (Ada, 29 December 2026)
**Question.** Is there a short rule that pushes a whole trio by one common sea, with the partners' answers, all partners at once, and doesn't go negative at strong exchange?
**Reasoning.** The set without fives has all of this at second order: k4(t) = int ds B[R(s), T(s)], B the exact birth of foursomes. It adds the pushes up as a convolution. Instead, keep each birth of a trio apart: theta_s(t), born theta_s(s) = 2A R R on the legs at time s, T(t) = int ds theta_s(t), and

    d theta_s/dt = V B[ rho(t) - rho(s), theta_s(t) ],    rho = int R dt,    dR/dt = A T + its transpose        (no losses: L = 0)

*Assumption, in words:* the sea that pushes a trio stays the same during that trio's life, and what the pushes have done so far is spread like a Gaussian. Exact for one frozen amplitude outside the trio, not for a slow partner in general (judge). *Exact:* energy, trio by trio; a uniform ride (B gives zero for a closed trio; by hand, no run); same as the exact series through c³ (checked: differs from the set without fives as c^6). *At equal energies the memory of a trio ends by itself,* as a Gaussian in its age, and nothing was put in for that.
**Outcome** (`push/birth-by-birth/`, lines before the runs; no losses, strangers at start, c = 1).

| Nets | energy negative: form C | without fives | energies off at t = 4 (median rms, mean energy 1): form C | without fives |
|---|---|---|---|---|
| 100 of six swirls, 2 trios a swirl, to t = 12 | **3** | 47 | .14 | .31 |
| 24 of six, 10 trios a swirl, to t = 6 | **1** | 24 | .054 | .43 |
| 6 of nine, 28 trios a swirl, to t = 6 | 0 | 6 | .039 | .60 |

By the line fixed before (one net is enough) **the form is out as it stands.** All four failures are nets where one swirl holds over 80% of all energy at the start (.81, .84, .90, .94), and no net below that failed; seen afterwards, not predicted. The whole table of averages goes impossible in 26 of the 100 (85 without fives).
At t = 4 with many partners the bare guess "all energies equal" misses by .085 and pairs by .048 (judge), so that column shows little.
**Label.** JUDGED: unsound as worded, not to be frozen; out (`judge/push_birth_by_birth_derivation.md`). Numbers of a screen; the lines were committed together with the runs, so their order can't be checked.
**What broke.** *With losses that differ, the form breaks at weak exchange too:* pushes are carried back along linear motion, and where one member loses more than the two it splits into, the weight of old pushes grows without end (one trio with losses 5, 1, 1: negative at every strength tried). *Without losses:* a strong swirl that feeds both partners of a trio; its share alone doesn't decide (judge). Beside one very strong swirl the unequal energies feed a trio faster than the common sea takes from it, and "spread like a Gaussian" then grows without a brake. The strong swirl should tire while it does so; the sea of the form doesn't, except through R.
**Free choices.** Birth by birth instead of a convolution: *not forced in general;* right for one frozen amplitude. Pushes counted by their total and not by their order; how losses enter; Gaussian start; zero means. The sea never changes during a trio's life: an assumption, wrong for quick partners. Gaussian spread: the same.
**Slips.** The first stepper was unstable for old births and showed 65 false failures; the crossings moved with the step, so it was replaced and all 100 nets rerun (first log kept, marked not used). Nine swirls: 6 of 12 nets done when the time ran out.
**Not checked.** Losses, stirring, shear, walls; strongly damped swirls and swirls that live on others (what broke earlier forms); a non-uniform ride; pairs beside it, which should also be good when every swirl has many random partners, so the last two rows of the table don't show that C beats pairs; what is in print (Tatsumi's modified cumulant expansion and van Kampen's cumulants are near); cost.
