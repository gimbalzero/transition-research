# The second program's numbers, small cases (Anatole, 26 December; committed before any comparison)
What is compared and the lines: [agreement.md](agreement.md). Use the column **step zero**. Energy as in Q5 (half the sum over all waves of the integral over the gap); waves (m, n) with all signs together. Tables made by `tools/v2_second_table.py` from the csv files in `run_logs/`.

**Do they count?** By the page's own lines:
- *Caps:* no map without certificate in any run used here; demand missed by 1e-6 at most, motion by motion.
- *Last change, step 0.01 to 0.005:* at most 0.21% for any number (<uv>, case S, t = 0.4); total energy below 0.1%, single waves at most 0.19%.
- *Energy budget at step 0.01, over the work done since the start:* case S 0.3% and case N 0.65% at t = 2. **Earlier it is above 1%:** S 1.5% at t = 0.2; N 4.8%, 2.8%, 1.2% at t = 0.2, 0.4, 1. My line didn't say at which time. Read strictly, S at 0.2 and N up to t = 1 fail it at step 0.01. The miss falls fourfold per halved step, and at 0.005 it is below 1% at every time read but N at 0.2 (1.2%). A third step, 0.0025 (0.3% there), confirms N's numbers: see below. The line isn't changed; the reader decides whether N at 0.2 counts.
- *Border:* 1e-6 against 1e-8 moves nothing by over 0.02%. No average went negative at any step in either case.
- *First numbers of N* that didn't count: `run_logs/first/`.

**Not blind:** energy at t = 0.4 in both cases (see agreement.md).
**Net, no line:** with three more functions of each type per mirror block (18 modes) and the same start recipe, energy moves by up to 1.7% (S) and 2.6% (N), <uv> by up to 1.4% and 2.1%. So these are numbers of this net, not of the equation.

## Case S
case S, border 1e-6, steps 0.01 and 0.005
| t | number | step 0.01 | step 0.005 | step zero | last change |
|---|---|---|---|---|---|
| 0.2 | energy | 25.2338 | 25.2367 | 25.2376 | +0.011% |
| 0.2 | largest <uv> | 2.35831 | 2.36296 | 2.36451 | +0.197% |
| 0.2 | energy of waves (0, 1) | 3.10751 | 3.1096 | 3.11029 | +0.067% |
| 0.2 | energy of waves (0, 2) | 1.43688 | 1.43672 | 1.43667 | -0.011% |
| 0.2 | energy of waves (1, 0) | 4.003 | 4.00305 | 4.00306 | +0.001% |
| 0.2 | energy of waves (1, 1) | 5.43219 | 5.43444 | 5.43519 | +0.041% |
| 0.2 | energy of waves (1, 2) | 2.69747 | 2.69681 | 2.69659 | -0.024% |
| 0.2 | energy of waves (2, 0) | 2.35293 | 2.35309 | 2.35314 | +0.007% |
| 0.2 | energy of waves (2, 1) | 3.92216 | 3.92258 | 3.92272 | +0.011% |
| 0.2 | energy of waves (2, 2) | 2.28168 | 2.28038 | 2.27994 | -0.057% |
| 0.2 | lowest average over the largest | 1.5e-05 | 1.1e-05 | | |
| 0.4 | energy | 19.0145 | 19.0232 | 19.0262 | +0.046% |
| 0.4 | largest <uv> | 1.74875 | 1.75244 | 1.75367 | +0.211% |
| 0.4 | energy of waves (0, 1) | 2.58741 | 2.59045 | 2.59146 | +0.117% |
| 0.4 | energy of waves (0, 2) | 1.04118 | 1.04135 | 1.04141 | +0.017% |
| 0.4 | energy of waves (1, 0) | 3.26795 | 3.26957 | 3.27011 | +0.050% |
| 0.4 | energy of waves (1, 1) | 4.17079 | 4.17374 | 4.17473 | +0.071% |
| 0.4 | energy of waves (1, 2) | 1.91854 | 1.9185 | 1.91849 | -0.002% |
| 0.4 | energy of waves (2, 0) | 1.68713 | 1.68768 | 1.68786 | +0.032% |
| 0.4 | energy of waves (2, 1) | 2.76188 | 2.76277 | 2.76306 | +0.032% |
| 0.4 | energy of waves (2, 2) | 1.57959 | 1.57918 | 1.57904 | -0.026% |
| 0.4 | lowest average over the largest | 3.2e-06 | 2.5e-06 | | |
| 1 | energy | 17.9025 | 17.9067 | 17.9081 | +0.023% |
| 1 | largest <uv> | 1.6687 | 1.66975 | 1.6701 | +0.063% |
| 1 | energy of waves (0, 1) | 2.64639 | 2.64871 | 2.64948 | +0.088% |
| 1 | energy of waves (0, 2) | 0.967212 | 0.967042 | 0.966986 | -0.018% |
| 1 | energy of waves (1, 0) | 3.08473 | 3.08629 | 3.08681 | +0.051% |
| 1 | energy of waves (1, 1) | 4.00461 | 4.00587 | 4.00629 | +0.031% |
| 1 | energy of waves (1, 2) | 1.76353 | 1.763 | 1.76283 | -0.030% |
| 1 | energy of waves (2, 0) | 1.49801 | 1.49834 | 1.49845 | +0.022% |
| 1 | energy of waves (2, 1) | 2.49985 | 2.49994 | 2.49997 | +0.003% |
| 1 | energy of waves (2, 2) | 1.4382 | 1.43755 | 1.43733 | -0.045% |
| 1 | lowest average over the largest | 1.3e-06 | 9.8e-07 | | |
| 1.5 | energy | 17.7057 | 17.7097 | 17.711 | +0.023% |
| 1.5 | largest <uv> | 1.54679 | 1.54742 | 1.54763 | +0.041% |
| 1.5 | energy of waves (0, 1) | 2.52459 | 2.52649 | 2.52712 | +0.075% |
| 1.5 | energy of waves (0, 2) | 0.93863 | 0.938423 | 0.938354 | -0.022% |
| 1.5 | energy of waves (1, 0) | 3.12286 | 3.12459 | 3.12517 | +0.056% |
| 1.5 | energy of waves (1, 1) | 3.93937 | 3.94056 | 3.94095 | +0.030% |
| 1.5 | energy of waves (1, 2) | 1.72994 | 1.72941 | 1.72924 | -0.030% |
| 1.5 | energy of waves (2, 0) | 1.51298 | 1.51336 | 1.51349 | +0.025% |
| 1.5 | energy of waves (2, 1) | 2.50778 | 2.50794 | 2.50799 | +0.006% |
| 1.5 | energy of waves (2, 2) | 1.42952 | 1.42891 | 1.4287 | -0.043% |
| 1.5 | lowest average over the largest | 1.1e-06 | 8.6e-07 | | |
| 2 | energy | 17.477 | 17.4807 | 17.482 | +0.022% |
| 2 | largest <uv> | 1.41498 | 1.41533 | 1.41545 | +0.025% |
| 2 | energy of waves (0, 1) | 2.39869 | 2.40016 | 2.40065 | +0.061% |
| 2 | energy of waves (0, 2) | 0.911283 | 0.911062 | 0.910989 | -0.024% |
| 2 | energy of waves (1, 0) | 3.16939 | 3.17123 | 3.17184 | +0.058% |
| 2 | energy of waves (1, 1) | 3.85309 | 3.85421 | 3.85458 | +0.029% |
| 2 | energy of waves (1, 2) | 1.69422 | 1.69372 | 1.69355 | -0.030% |
| 2 | energy of waves (2, 0) | 1.52853 | 1.52896 | 1.52911 | +0.028% |
| 2 | energy of waves (2, 1) | 2.5053 | 2.50554 | 2.50562 | +0.009% |
| 2 | energy of waves (2, 2) | 1.41644 | 1.41587 | 1.41568 | -0.040% |
| 2 | lowest average over the largest | 9.8e-07 | 7.3e-07 | | |

## Case N
case N, border 1e-6, steps 0.01 and 0.005
| t | number | step 0.01 | step 0.005 | step zero | last change |
|---|---|---|---|---|---|
| 0.2 | energy | 16.567 | 16.5675 | 16.5677 | +0.003% |
| 0.2 | largest <uv> | 2.15165 | 2.15591 | 2.15733 | +0.197% |
| 0.2 | energy of waves (0, 1) | 2.20714 | 2.20873 | 2.20926 | +0.072% |
| 0.2 | energy of waves (0, 2) | 0.887372 | 0.887186 | 0.887124 | -0.021% |
| 0.2 | energy of waves (1, 0) | 2.76534 | 2.76507 | 2.76498 | -0.010% |
| 0.2 | energy of waves (1, 1) | 3.73819 | 3.73954 | 3.73999 | +0.036% |
| 0.2 | energy of waves (1, 2) | 1.63153 | 1.63085 | 1.63062 | -0.042% |
| 0.2 | energy of waves (2, 0) | 1.53087 | 1.53071 | 1.53065 | -0.011% |
| 0.2 | energy of waves (2, 1) | 2.50149 | 2.50146 | 2.50145 | -0.001% |
| 0.2 | energy of waves (2, 2) | 1.30506 | 1.30398 | 1.30361 | -0.083% |
| 0.2 | lowest average over the largest | 1.6e-05 | 1.3e-05 | | |
| 0.4 | energy | 6.74049 | 6.74567 | 6.74739 | +0.077% |
| 0.4 | largest <uv> | 1.15562 | 1.15783 | 1.15857 | +0.191% |
| 0.4 | energy of waves (0, 1) | 1.23296 | 1.23523 | 1.23599 | +0.184% |
| 0.4 | energy of waves (0, 2) | 0.302597 | 0.302711 | 0.302749 | +0.038% |
| 0.4 | energy of waves (1, 0) | 1.3595 | 1.36019 | 1.36042 | +0.051% |
| 0.4 | energy of waves (1, 1) | 1.65586 | 1.6576 | 1.65818 | +0.105% |
| 0.4 | energy of waves (1, 2) | 0.503753 | 0.503735 | 0.503729 | -0.003% |
| 0.4 | energy of waves (2, 0) | 0.538553 | 0.53873 | 0.538789 | +0.033% |
| 0.4 | energy of waves (2, 1) | 0.813022 | 0.813361 | 0.813474 | +0.042% |
| 0.4 | energy of waves (2, 2) | 0.334246 | 0.33411 | 0.334065 | -0.041% |
| 0.4 | lowest average over the largest | 1.9e-06 | 1.4e-06 | | |
| 1 | energy | 1.66318 | 1.6645 | 1.66494 | +0.079% |
| 1 | largest <uv> | 0.343726 | 0.344162 | 0.344308 | +0.127% |
| 1 | energy of waves (0, 1) | 0.844237 | 0.844922 | 0.845151 | +0.081% |
| 1 | energy of waves (0, 2) | 0.0459109 | 0.0459599 | 0.0459763 | +0.107% |
| 1 | energy of waves (1, 0) | 0.322222 | 0.322384 | 0.322438 | +0.050% |
| 1 | energy of waves (1, 1) | 0.30173 | 0.302024 | 0.302122 | +0.097% |
| 1 | energy of waves (1, 2) | 0.0376414 | 0.0376755 | 0.0376869 | +0.091% |
| 1 | energy of waves (2, 0) | 0.0444423 | 0.0444756 | 0.0444867 | +0.075% |
| 1 | energy of waves (2, 1) | 0.0543263 | 0.0543758 | 0.0543923 | +0.091% |
| 1 | energy of waves (2, 2) | 0.0126688 | 0.0126808 | 0.0126849 | +0.095% |
| 1 | lowest average over the largest | 6.3e-09 | 3.0e-09 | | |
| 1.5 | energy | 0.997343 | 0.997982 | 0.998195 | +0.064% |
| 1.5 | largest <uv> | 0.190468 | 0.190695 | 0.190771 | +0.119% |
| 1.5 | energy of waves (0, 1) | 0.769984 | 0.770404 | 0.770543 | +0.054% |
| 1.5 | energy of waves (0, 2) | 0.0138802 | 0.0139017 | 0.0139089 | +0.155% |
| 1.5 | energy of waves (1, 0) | 0.114592 | 0.114665 | 0.114689 | +0.064% |
| 1.5 | energy of waves (1, 1) | 0.0763195 | 0.0764118 | 0.0764426 | +0.121% |
| 1.5 | energy of waves (1, 2) | 0.0064007 | 0.00641098 | 0.0064144 | +0.160% |
| 1.5 | energy of waves (2, 0) | 0.00645423 | 0.00646276 | 0.00646561 | +0.132% |
| 1.5 | energy of waves (2, 1) | 0.00823857 | 0.00825037 | 0.0082543 | +0.143% |
| 1.5 | energy of waves (2, 2) | 0.00147364 | 0.00147588 | 0.00147662 | +0.151% |
| 1.5 | lowest average over the largest | 3.0e-10 | 1.4e-10 | | |
| 2 | energy | 0.663501 | 0.663953 | 0.664104 | +0.068% |
| 2 | largest <uv> | 0.0993451 | 0.0994646 | 0.0995045 | +0.120% |
| 2 | energy of waves (0, 1) | 0.59011 | 0.590509 | 0.590641 | +0.067% |
| 2 | energy of waves (0, 2) | 0.00454694 | 0.00455567 | 0.00455858 | +0.192% |
| 2 | energy of waves (1, 0) | 0.0401231 | 0.0401451 | 0.0401525 | +0.055% |
| 2 | energy of waves (1, 1) | 0.0240969 | 0.0241137 | 0.0241194 | +0.070% |
| 2 | energy of waves (1, 2) | 0.00177771 | 0.00178018 | 0.00178101 | +0.139% |
| 2 | energy of waves (2, 0) | 0.00102609 | 0.00102766 | 0.00102819 | +0.153% |
| 2 | energy of waves (2, 1) | 0.00156354 | 0.00156576 | 0.0015665 | +0.142% |
| 2 | energy of waves (2, 2) | 0.000256256 | 0.000256646 | 0.000256776 | +0.152% |
| 2 | lowest average over the largest | 2.7e-11 | 1.3e-11 | | |

## Case N once more from steps 0.005 and 0.0025
case N, border 1e-6, steps 0.005 and 0.0025
| t | number | step 0.005 | step 0.0025 | step zero | last change |
|---|---|---|---|---|---|
| 0.2 | energy | 16.5675 | 16.5686 | 16.569 | +0.007% |
| 0.2 | largest <uv> | 2.15591 | 2.15724 | 2.15768 | +0.062% |
| 0.2 | lowest average over the largest | 1.3e-05 | 1.2e-05 | | |
| 0.4 | energy | 6.74567 | 6.74764 | 6.7483 | +0.029% |
| 0.4 | largest <uv> | 1.15783 | 1.15858 | 1.15883 | +0.064% |
| 0.4 | lowest average over the largest | 1.4e-06 | 1.3e-06 | | |
| 1 | energy | 1.6645 | 1.66505 | 1.66523 | +0.033% |
| 1 | largest <uv> | 0.344162 | 0.344332 | 0.344389 | +0.049% |
| 1 | lowest average over the largest | 3.0e-09 | 1.5e-09 | | |
| 1.5 | energy | 0.997982 | 0.998303 | 0.99841 | +0.032% |
| 1.5 | largest <uv> | 0.190695 | 0.190798 | 0.190832 | +0.054% |
| 1.5 | lowest average over the largest | 1.4e-10 | 6.8e-11 | | |
| 2 | energy | 0.663953 | 0.664211 | 0.664296 | +0.039% |
| 2 | largest <uv> | 0.0994646 | 0.0995241 | 0.0995439 | +0.060% |
| 2 | lowest average over the largest | 1.3e-11 | 6.3e-12 | | |

## Case B, start of the big case
Steps 0.02 and 0.01 only, so step zero hangs on second order, which isn't shown here (two steps can't). Every map certified; energy budget at step 0.01 missed by 0.46% of the work at t = 1 (1.2% at 0.2). Last change below the lines (1% and 2%), at t = 0.2 only just for <uv> (1.86%). Program run at commits 5c2e715 and 37b3105, the same code.

case B, border 1e-6, steps 0.02 and 0.01
| t | number | step 0.02 | step 0.01 | step zero | last change |
|---|---|---|---|---|---|
| 0.2 | energy | 2.9019 | 2.90666 | 2.90825 | +0.164% |
| 0.2 | largest <uv> | 0.855288 | 0.871499 | 0.876903 | +1.860% |
| 0.2 | lowest average over the largest | 4.9e-06 | 1.9e-06 | | |
| 0.4 | energy | 2.04067 | 2.0472 | 2.04938 | +0.319% |
| 0.4 | largest <uv> | 0.635867 | 0.643937 | 0.646627 | +1.253% |
| 0.4 | lowest average over the largest | 1.1e-06 | 4.1e-07 | | |
| 0.6 | energy | 1.7312 | 1.73892 | 1.74149 | +0.444% |
| 0.6 | largest <uv> | 0.516228 | 0.521457 | 0.5232 | +1.003% |
| 0.6 | lowest average over the largest | 3.0e-07 | 1.1e-07 | | |
| 0.8 | energy | 1.62525 | 1.63356 | 1.63632 | +0.508% |
| 0.8 | largest <uv> | 0.448764 | 0.452891 | 0.454267 | +0.911% |
| 0.8 | lowest average over the largest | 1.0e-07 | 3.8e-08 | | |
| 1 | energy | 1.61859 | 1.62718 | 1.63004 | +0.528% |
| 1 | largest <uv> | 0.416381 | 0.420029 | 0.421245 | +0.869% |
| 1 | lowest average over the largest | 4.1e-08 | 1.6e-08 | | |

## Note added after the comparison of S and N, 26 December (no number above is changed)
**"Largest <uv>" is read slightly wrong, as Casimira suspected.** The 24 (48) points were reached through a polynomial over my own 26 (50) Gauss points, but <uv> has degree 30 (62), so that isn't exact. Against the fields themselves the reading is off by -0.055% at the start of S and N, +0.03% late in S, below 0.003% late in N, +0.03% late in B, and +0.10% at the start of D (`tools/v2_second_uv.py`, `run_logs/uv_reading.log`). It is a reading error only: the mean flow is driven by <uv> at the program's own points, where all integrals are exact. Case D is read the same way, so that its rule doesn't change under way.

## Case D, where the cap works hard
Every map certified; energy budget missed by 0.003% of the work at step 0.01; largest last change 0.09%; border 1e-6 against 1e-8 at most 0.011%. No average negative. Committed before I saw any number of the first program on D.

case D, border 1e-6, steps 0.01 and 0.005
| t | number | step 0.01 | step 0.005 | step zero | last change |
|---|---|---|---|---|---|
| 0.2 | energy | 0.834018 | 0.834025 | 0.834027 | +0.001% |
| 0.2 | largest <uv> | 0.181725 | 0.181799 | 0.181823 | +0.040% |
| 0.2 | energy of waves (0, 1) | 0.119444 | 0.119446 | 0.119447 | +0.002% |
| 0.2 | energy of waves (0, 2) | 0.109691 | 0.109696 | 0.109697 | +0.004% |
| 0.2 | energy of waves (1, 0) | 0.0666453 | 0.0666372 | 0.0666345 | -0.012% |
| 0.2 | energy of waves (1, 1) | 0.163429 | 0.163436 | 0.163439 | +0.004% |
| 0.2 | energy of waves (1, 2) | 0.15081 | 0.150823 | 0.150828 | +0.009% |
| 0.2 | energy of waves (2, 0) | 0.0503646 | 0.0503534 | 0.0503497 | -0.022% |
| 0.2 | energy of waves (2, 1) | 0.096354 | 0.0963475 | 0.0963453 | -0.007% |
| 0.2 | energy of waves (2, 2) | 0.0772796 | 0.0772853 | 0.0772872 | +0.007% |
| 0.2 | lowest average over the largest | 3.4e-06 | 3.3e-06 | | |
| 0.4 | energy | 0.689769 | 0.689802 | 0.689814 | +0.005% |
| 0.4 | largest <uv> | 0.143623 | 0.143739 | 0.143778 | +0.081% |
| 0.4 | energy of waves (0, 1) | 0.164187 | 0.164206 | 0.164212 | +0.012% |
| 0.4 | energy of waves (0, 2) | 0.127757 | 0.127737 | 0.12773 | -0.016% |
| 0.4 | energy of waves (1, 0) | 0.0514916 | 0.0514815 | 0.0514782 | -0.020% |
| 0.4 | energy of waves (1, 1) | 0.122786 | 0.122795 | 0.122798 | +0.007% |
| 0.4 | energy of waves (1, 2) | 0.0939051 | 0.0939212 | 0.0939266 | +0.017% |
| 0.4 | energy of waves (2, 0) | 0.0353125 | 0.0353206 | 0.0353232 | +0.023% |
| 0.4 | energy of waves (2, 1) | 0.0608983 | 0.0609131 | 0.060918 | +0.024% |
| 0.4 | energy of waves (2, 2) | 0.0334311 | 0.0334281 | 0.0334271 | -0.009% |
| 0.4 | lowest average over the largest | 6.9e-07 | 6.7e-07 | | |
| 1 | energy | 0.607526 | 0.607584 | 0.607603 | +0.010% |
| 1 | largest <uv> | 0.0968008 | 0.096796 | 0.0967945 | -0.005% |
| 1 | energy of waves (0, 1) | 0.342786 | 0.342896 | 0.342933 | +0.032% |
| 1 | energy of waves (0, 2) | 0.12933 | 0.129262 | 0.12924 | -0.052% |
| 1 | energy of waves (1, 0) | 0.0253613 | 0.0253584 | 0.0253574 | -0.011% |
| 1 | energy of waves (1, 1) | 0.0514007 | 0.051411 | 0.0514145 | +0.020% |
| 1 | energy of waves (1, 2) | 0.0213855 | 0.0213923 | 0.0213945 | +0.032% |
| 1 | energy of waves (2, 0) | 0.0114445 | 0.0114433 | 0.0114429 | -0.011% |
| 1 | energy of waves (2, 1) | 0.0182631 | 0.018266 | 0.018267 | +0.016% |
| 1 | energy of waves (2, 2) | 0.00755439 | 0.00755425 | 0.0075542 | -0.002% |
| 1 | lowest average over the largest | 2.8e-08 | 1.4e-08 | | |
| 1.5 | energy | 0.642429 | 0.642506 | 0.642532 | +0.012% |
| 1.5 | largest <uv> | 0.0827903 | 0.082782 | 0.0827793 | -0.010% |
| 1.5 | energy of waves (0, 1) | 0.481456 | 0.48161 | 0.481661 | +0.032% |
| 1.5 | energy of waves (0, 2) | 0.0941921 | 0.0941058 | 0.094077 | -0.092% |
| 1.5 | energy of waves (1, 0) | 0.0152579 | 0.0152598 | 0.0152605 | +0.013% |
| 1.5 | energy of waves (1, 1) | 0.0279322 | 0.0279397 | 0.0279422 | +0.027% |
| 1.5 | energy of waves (1, 2) | 0.00846531 | 0.0084649 | 0.00846477 | -0.005% |
| 1.5 | energy of waves (2, 0) | 0.00497242 | 0.00497229 | 0.00497225 | -0.003% |
| 1.5 | energy of waves (2, 1) | 0.00717305 | 0.00717358 | 0.00717376 | +0.007% |
| 1.5 | energy of waves (2, 2) | 0.0029806 | 0.00297999 | 0.00297979 | -0.021% |
| 1.5 | lowest average over the largest | 4.3e-09 | 2.1e-09 | | |
| 2 | energy | 0.680754 | 0.68083 | 0.680855 | +0.011% |
| 2 | largest <uv> | 0.0671457 | 0.0671409 | 0.0671393 | -0.007% |
| 2 | energy of waves (0, 1) | 0.586237 | 0.586357 | 0.586397 | +0.020% |
| 2 | energy of waves (0, 2) | 0.0608238 | 0.0607815 | 0.0607674 | -0.070% |
| 2 | energy of waves (1, 0) | 0.00927517 | 0.00927576 | 0.00927596 | +0.006% |
| 2 | energy of waves (1, 1) | 0.0140621 | 0.0140622 | 0.0140622 | +0.000% |
| 2 | energy of waves (1, 2) | 0.00381014 | 0.003809 | 0.00380862 | -0.030% |
| 2 | energy of waves (2, 0) | 0.00215567 | 0.00215531 | 0.00215519 | -0.017% |
| 2 | energy of waves (2, 1) | 0.00302212 | 0.00302183 | 0.00302173 | -0.010% |
| 2 | energy of waves (2, 2) | 0.00136746 | 0.00136703 | 0.00136688 | -0.032% |
| 2 | lowest average over the largest | 9.3e-10 | 4.6e-10 | | |

**Correction to this note, 26 December, 13:45 UTC.** The sizes above were measured at the start and at the last saved state only, and I called them the largest. They aren't: early in case D the reading is **-0.21% at t = 0.2 and -0.30% at t = 0.4** (`run_logs/uv_reading_early.log`). In case B at t = 0.2 it is -0.17% at both steps. Early values of S and N weren't measured. Still a reading error only.
