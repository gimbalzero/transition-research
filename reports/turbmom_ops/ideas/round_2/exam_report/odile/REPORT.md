EXAMINER REPORT  mode=EXAMINE  commit=244d392d39cee472abaa5ac21e0ee78d48b7deb0

## Summary

Verdict rule used: a card is not excluded if no condition is dead. ALIVE means not excluded, not "passed".

| card | verdict on the form handed in | dead conditions | undecided conditions |
|---|---|---|---|
| 1 | **ALIVE** | none | W6 channel 298, 396; W4 plate 252, 359 |
| 2 | **FORM DEAD** | W2 channel 109, 150; W6 channel 298 | W1 pipe 1000; W2 pipe 181 |
| 3 | **FORM DEAD** | W2 pipe 181, channel 109 | W2 channel 150; W4 plate 359 |
| 4 | **FORM DEAD** | W1 pipe 361, 550, 1000; W2 pipe 181 | W6 channel 298; W4 plate 252, 359 |
| 5 | **FORM DEAD** | W1 pipe 361, 550; W2 channel 109, 150; W6 channel 298, 396 | W4 plate 359 |
| 6 | **FORM DEAD** | W2 channel 109, 150 | W1 pipe 1000; W4 plate 252, 359 |
| 7 | **FORM DEAD** | W1 pipe 361; W2 channel 109, 150; W6 channel 298, 396 | W1 pipe 550; W6 channel 643 |
| 8 | **FORM DEAD** | W1 pipe 361, 550 | W6 channel 298; W4 plate 252, 359 |

No core is judged dead. No exact result contradicts one, and each card is one form of its own claim.

### Read this beside the table

1. **The handed constants don't all give zero error at channel 5186.** Friction error there, as handed: card 1 +0.02%, 2 +0.21%, 3 -0.12% (no constant), 4 -0.05%, 5 +0.20%, 6 0.00%, 7 +0.02%, 8 0.00%. The table above uses the laws as handed (brief, step 1); the last column of each card's table gives the constant reset to zero error. No death appears or disappears. **Two held states become undecided when reset: card 2, W6 channel 396; card 5, W6 channel 643.**
2. **Close calls** (within 0.1 point of friction of a band edge): card 2 channel 396 (held by 0.006), card 2 pipe 181 (undecided, 0.024 past held), card 7 pipe 550 (undecided, 0.063), card 1 channel 396 (undecided, 0.077), card 5 channel 643 (held by 0.095). In W4: card 3 plate 252 is held by 0.0014 in ln S (0.0008 with 301 heights).
3. **W6:** channel 298 has one source. By the line's own note, the 5186 target's ±0.25% moves each W6 error by about 0.6 points (I did not recompute that). "Held" in W6 means "not killed".
4. **Card 1, channel 109:** the card's script stops with "bulk number doesn't rise with Re_tau". The cause is its own quadrature noise (a staircase from the grid it finds the lowest birth on). With its birth quadrature ten times finer it gives +0.459% held, as my code does.
5. **W3** holds for all eight by one exact bound: each law has 0 <= S <= tau, so -uv = tau - S is never larger than the total stress, which stays finite at a fixed height. Checked numerically on the unbounded layer with a rising stress. Card 5 has no turbulent solution there: I read that as "no divergence, held". Read as "no solution", it would be "not run"; nothing else changes.

## Method

- **Two codes.** `laws.py` is coded from the card texts; the card scripts are the second code. Line numbers: my code with my own step-4a search, and the script through `starter.at_bulk`. Both use `starter.solve` (the only permitted solver), so the bulk velocity was also recomputed from S by a second quadrature (by parts); it moves no error by more than 0.0001 points.
- **Grid:** every line number at n = 4000 and 8000.
- **Error** is (Re_tau,model / Re_tau,data)^2 - 1 at the data's bulk number.
- **W4:** mean over 31 heights, y+ 10 to 40; also 301 heights and a finer grid. "Same for data" read as data plate over data channel 5186 (file shear column). Differentiating the files' mean velocity instead lowers each miss by about 0.003; no state changes.
- **Margins** are to the band edges, in points of friction (W1, W2, W6) or in ln S (W4). A death found by the two bracket solves has no size.

## Table: card by line by condition

### Card 1

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | -0.469% | 2% | 1.231 inside held | 0.0000 | **held** | -0.499% held |
| W1 | pipe 550 | -0.385% | 2% | 1.315 inside held | 0.0001 | **held** | -0.414% held |
| W1 | pipe 1000 | +0.616% | 2% | 1.084 inside held | 0.0000 | **held** | +0.589% held |
| W2 | pipe 181 | +2.188% | 3% | 0.512 inside held | 0.0000 | **held** | +2.154% held |
| W2 | channel 109 | +0.459% | 3% | 2.241 inside held | 0.0000 | **held** | +0.417% held |
| W2 | channel 150 | -1.544% | 3% | 1.156 inside held | 0.0000 | **held** | -1.578% held |
| W6 | channel 298 | -2.197% | 2% | 0.103 to nearest edge | 0.0000 | **undecided** | -2.226% undecided |
| W6 | channel 396 | -1.777% | 2% | 0.077 to nearest edge | 0.0000 | **undecided** | -1.805% undecided |
| W6 | channel 643 | -0.814% | 2% | 0.886 inside held | 0.0000 | **held** | -0.841% held |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | +0.0415 | 0.034, band 0.017 | 0.0095 to nearest edge | grid 0.0002; 301 heights +0.0421 | **undecided** | +0.0415 undecided |
| W4 | plate 359 | +0.0392 | 0.034, band 0.017 | 0.0118 to nearest edge | grid 0.0001; 301 heights +0.0396 | **undecided** | +0.0392 undecided |

### Card 2

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | -0.383% | 2% | 1.317 inside held | 0.0001 | **held** | -0.642% held |
| W1 | pipe 550 | +0.646% | 2% | 1.054 inside held | 0.0001 | **held** | +0.387% held |
| W1 | pipe 1000 | +2.000% | 2% | 0.300 to nearest edge | 0.0000 | **undecided** | +1.746% undecided |
| W2 | pipe 181 | -2.724% | 3% | 0.024 to nearest edge | 0.0000 | **undecided** | -2.968% undecided |
| W2 | channel 109 | beyond -3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond -3.3% |
| W2 | channel 150 | beyond -3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond -3.3% |
| W6 | channel 298 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W6 | channel 396 | -1.694% | 2% | 0.006 inside held | 0.0000 | **held** | -1.943% undecided |
| W6 | channel 643 | -0.283% | 2% | 1.417 inside held | 0.0000 | **held** | -0.529% held |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | -0.0062 | 0.034, band 0.017 | 0.0108 inside held | grid 0.0002; 301 heights -0.0055 | **held** | -0.0062 held |
| W4 | plate 359 | +0.0126 | 0.034, band 0.017 | 0.0044 inside held | grid 0.0002; 301 heights +0.0131 | **held** | +0.0126 held |

### Card 3

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | -0.643% | 2% | 1.057 inside held | 0.0000 | **held** | no constant |
| W1 | pipe 550 | -1.317% | 2% | 0.383 inside held | 0.0000 | **held** | no constant |
| W1 | pipe 1000 | -0.992% | 2% | 0.708 inside held | 0.0000 | **held** | no constant |
| W2 | pipe 181 | beyond +3.3% | 3% | no size | verdict same at 2n | **dead** | no constant |
| W2 | channel 109 | beyond +3.3% | 3% | no size | verdict same at 2n | **dead** | no constant |
| W2 | channel 150 | +2.943% | 3% | 0.243 to nearest edge | 0.0000 | **undecided** | no constant |
| W6 | channel 298 | +0.014% | 2% | 1.686 inside held | 0.0000 | **held** | no constant |
| W6 | channel 396 | -0.009% | 2% | 1.692 inside held | 0.0000 | **held** | no constant |
| W6 | channel 643 | +0.386% | 2% | 1.314 inside held | 0.0000 | **held** | no constant |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | +0.0156 | 0.034, band 0.017 | 0.0014 inside held | grid 0.0002; 301 heights +0.0162 | **held** | no constant |
| W4 | plate 359 | +0.0247 | 0.034, band 0.017 | 0.0077 to nearest edge | grid 0.0002; 301 heights +0.0251 | **undecided** | no constant |

### Card 4

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | beyond +2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond +2.3% |
| W1 | pipe 550 | beyond +2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond +2.3% |
| W1 | pipe 1000 | beyond +2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond +2.3% |
| W2 | pipe 181 | beyond +3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond +3.3% |
| W2 | channel 109 | +0.052% | 3% | 2.648 inside held | 0.0000 | **held** | +0.120% held |
| W2 | channel 150 | -2.180% | 3% | 0.520 inside held | 0.0001 | **held** | -2.114% held |
| W6 | channel 298 | -2.059% | 2% | 0.241 to nearest edge | 0.0000 | **undecided** | -1.995% undecided |
| W6 | channel 396 | -1.459% | 2% | 0.241 inside held | 0.0001 | **held** | -1.396% held |
| W6 | channel 643 | -0.372% | 2% | 1.328 inside held | 0.0001 | **held** | -0.311% held |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | +0.0313 | 0.034, band 0.017 | 0.0143 to nearest edge | grid 0.0002; 301 heights +0.0319 | **undecided** | +0.0313 undecided |
| W4 | plate 359 | +0.0319 | 0.034, band 0.017 | 0.0149 to nearest edge | grid 0.0002; 301 heights +0.0324 | **undecided** | +0.0319 undecided |

### Card 5

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W1 | pipe 550 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W1 | pipe 1000 | -1.164% | 2% | 0.536 inside held | 0.0000 | **held** | -1.404% held |
| W2 | pipe 181 | -0.745% | 3% | 1.955 inside held | 0.0000 | **held** | -1.032% held |
| W2 | channel 109 | beyond -3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond -3.3% |
| W2 | channel 150 | beyond -3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond -3.3% |
| W6 | channel 298 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W6 | channel 396 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W6 | channel 643 | -1.605% | 2% | 0.095 inside held | 0.0001 | **held** | -1.853% undecided |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** (no turbulent solution there; see below) | same |
| W4 | plate 252 | +0.0141 | 0.034, band 0.017 | 0.0029 inside held | grid 0.0002; 301 heights +0.0149 | **held** | +0.0142 held |
| W4 | plate 359 | +0.0235 | 0.034, band 0.017 | 0.0065 to nearest edge | grid 0.0002; 301 heights +0.0240 | **undecided** | +0.0235 undecided |

### Card 6

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | +0.968% | 2% | 0.732 inside held | 0.0001 | **held** | same |
| W1 | pipe 550 | +1.177% | 2% | 0.523 inside held | 0.0000 | **held** | same |
| W1 | pipe 1000 | +2.031% | 2% | 0.269 to nearest edge | 0.0000 | **undecided** | same |
| W2 | pipe 181 | +2.299% | 3% | 0.401 inside held | 0.0000 | **held** | same |
| W2 | channel 109 | beyond +3.3% | 3% | no size | verdict same at 2n | **dead** | same |
| W2 | channel 150 | beyond +3.3% | 3% | no size | verdict same at 2n | **dead** | same |
| W6 | channel 298 | +1.279% | 2% | 0.421 inside held | 0.0000 | **held** | same |
| W6 | channel 396 | +1.002% | 2% | 0.698 inside held | 0.0000 | **held** | same |
| W6 | channel 643 | +0.929% | 2% | 0.771 inside held | 0.0000 | **held** | same |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | +0.0286 | 0.034, band 0.017 | 0.0116 to nearest edge | grid 0.0002; 301 heights +0.0295 | **undecided** | same |
| W4 | plate 359 | +0.0314 | 0.034, band 0.017 | 0.0144 to nearest edge | grid 0.0002; 301 heights +0.0320 | **undecided** | same |

### Card 7

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W1 | pipe 550 | -1.763% | 2% | 0.063 to nearest edge | 0.0000 | **undecided** | -1.783% undecided |
| W1 | pipe 1000 | -0.085% | 2% | 1.615 inside held | 0.0001 | **held** | -0.106% held |
| W2 | pipe 181 | -0.749% | 3% | 1.951 inside held | 0.0000 | **held** | -0.766% held |
| W2 | channel 109 | beyond -3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond -3.3% |
| W2 | channel 150 | beyond -3.3% | 3% | no size | verdict same at 2n | **dead** | dead beyond -3.3% |
| W6 | channel 298 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W6 | channel 396 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | dead beyond -2.3% |
| W6 | channel 643 | -2.108% | 2% | 0.192 to nearest edge | 0.0000 | **undecided** | -2.128% undecided |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | -0.0130 | 0.034, band 0.017 | 0.0040 inside held | grid 0.0002; 301 heights -0.0123 | **held** | -0.0130 held |
| W4 | plate 359 | +0.0069 | 0.034, band 0.017 | 0.0101 inside held | grid 0.0001; 301 heights +0.0073 | **held** | +0.0069 held |

### Card 8

| line | condition | number | limit | margin (points of friction; W4 in ln S) | grid change | state (as handed) | constant reset |
|---|---|---|---|---|---|---|---|
| W1 | pipe 361 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | same |
| W1 | pipe 550 | beyond -2.3% | 2% | no size | verdict same at 2n | **dead** | same |
| W1 | pipe 1000 | -1.524% | 2% | 0.175 inside held | 0.0001 | **held** | same |
| W2 | pipe 181 | -0.961% | 3% | 1.739 inside held | 0.0000 | **held** | same |
| W2 | channel 109 | -0.700% | 3% | 2.000 inside held | 0.0000 | **held** | same |
| W2 | channel 150 | -2.471% | 3% | 0.229 inside held | 0.0000 | **held** | same |
| W6 | channel 298 | -2.050% | 2% | 0.250 to nearest edge | 0.0000 | **undecided** | same |
| W6 | channel 396 | -1.401% | 2% | 0.299 inside held | 0.0000 | **held** | same |
| W6 | channel 643 | -0.300% | 2% | 1.400 inside held | 0.0000 | **held** | same |
| W3 | unbounded layer, wall stress to zero | bounded by the total stress | finite | — | — | **held** | same |
| W4 | plate 252 | +0.0208 | 0.034, band 0.017 | 0.0038 to nearest edge | grid 0.0002; 301 heights +0.0214 | **undecided** | same |
| W4 | plate 359 | +0.0276 | 0.034, band 0.017 | 0.0106 to nearest edge | grid 0.0002; 301 heights +0.0280 | **undecided** | same |
## The laws, deaths and checks of step 2

Common to all: wall units, S + (-uv) = tau, and where a length l is named, S + l^2 S|S| = tau.

**Card 1.** Theta = 0.41 y (1-e^{-y/A}) v; R = 1-(1+1/(1.5 Theta))^{-3/2}; l^2 = (1-R)/R^2. v^2 is the mean of tau(h) a over births h above M = max(y, h0) with weight g 2M^2/h^3; h0 is the lowest h with h sqrt(tau) >= A. Pipe: a = sqrt((R-h)/(R-y)). Plate: g = 1/(1+5.5(h/H)^6). A = 31.4 set on channel 5186 (24 to 46); 0.41 and index 5/2 assumed; power 1/4 and the floor = A chosen after sight.
- Codable: yes, except the plate's upper limit. The idea says H, the script 2H. Both computed: the misses differ by at most 0.0003 from my 2H value and give the same state.
- Script against mine: channel and pipe agree (U_b within 0.012%); **on the plate the script's 600-point birth quadrature is off** (S up to 0.6% low at y+ 10 to 40). An adaptive quadrature agrees with my code. W4 misses: script +0.0380, +0.0375; mine +0.0415, +0.0392. Same state.
- W4 and the others: no death. **ALIVE.**

**Card 2.** l = w/(1+(w/0.12h)^4)^{1/4} exp(-(11.25p + 2756 max(0,p)^2)), w = 0.40 y (1-e^{-y/A}). Load p = 1/h channel, 4/(3R) pipe, 0 plate. A = 26.09 set on 5186 (22 to 32); 11.25 and 2756 read from the four pipes; chi = 2/3 chosen after sight.
- Codable: yes. For a forced flow the card says J is the mean force density; I took minus the stress slope at the wall. The script always takes 1/h (matters for E1, E2 only).
- Script against mine: identical.
- **Death:** friction too low (shear rises too much) in channels 109, 150, 298. Broke: the one load factor, with numbers read from pipes, serving channels at low Reynolds number. I did not separate its two terms. Reaches this form only.
- Worth another look if: the two numbers are obtained without pipe data and then shorten less in these channels.

**Card 3.** l^2 = 0.160801 y^2 (1-e^{-sqrt(y^2|t|/635.04)})^2 min(|t|,1)^1.278 a^0.704; a = 1-y/R in a pipe, else 1. No constant set.
- Codable: yes. Script against mine: identical.
- **Death:** friction too high (shear rises too little) at pipe 181 and channel 109. Broke: a fixed power of the local tension giving enough shortening at the lowest Reynolds numbers. With the power x1.5 those two come inside, and W1 and W6 conditions die (step 6). Reaches this form only.
- Worth another look if: the dependence on tension is derived or measured, and is stronger below Re_tau 200 than this power without changing the higher ones.

**Card 4.** Q = 0.40 y (tau-S)S/u_s; Phi - L^2 Phi'' = Q, no flux at the wall; r = max(Phi/Phi0, 0), Phi0 for tau = 1; l = 0.40 y (1-e^{-y/A}) r; S = 0 where tau <= 0. Channel load mirrored about h, pipe load zero beyond R, plate edge 1.6h. A = 23.9 set on 5186 (18 to 30); L = 25 chosen after sight.
- Codable: yes. u_s is not stated for the unbounded layer (no effect on W3).
- Script against mine: I solve the field equation by images on a fine wall grid; the script uses finite differences on a uniform grid. Friction agrees within 0.0001 points; at 5186 the script's S at y+ 5 is 0.2% low (its grid is coarser there).
- **Death:** friction too high (shear rises too little) in all four pipes; no channel condition is dead. Broke: the pipe heard as a flat wall with this width. I can't say which of the two. Reaches this form only.
- Worth another look if: a derived pipe form of the sum lowers pipe friction by what is needed and leaves the channel alone.

**Card 5.** l = lambda 0.40 y (1-e^{-y/A}); lambda is the larger root in [0.05, 2.5] of integral_10^40 (S(tau-S) - tau g) dy = 0, g = S_w(1-S_w) at constant stress. A = 29.106 set on 5186 (27 to 31); band and weight chosen after sight.
- Codable: yes. Script against mine: agree (U_b within 3e-7).
- **Death:** friction too low (shear rises too much) at pipes 361, 550 and channels 109 to 396. Broke: a fixed income share over y+ 10-40 met by one length factor, down to these Reynolds numbers. Reaches this form only.
- Worth another look if: the income of the window is derived and comes out below tau g at low Reynolds number.

**Card 6.** y_o = min(40, h); g = max(0, tau(y_o) a(y_o)/a(min(y,y_o))) (tau over its largest value up to y_o); e = min(max(y-y_o,0)/h, 1); F = (2-e)(3-4e+2e^2)/6; K = 1 + g (sqrt(1+4(kappa y F (1-e^{-y/26}))^2) - 1)/2; S = tau/K. kappa = 0.4185 set on 5186 (0.39 to 0.45); 40, linear share chosen after sight.
- Codable: yes. Script against mine: identical.
- **Death:** friction too high (shear rises too little) at channels 109, 150. Broke: one linear share held at y+ 40 for every sheet below, at the lowest Reynolds numbers (the author lists this weakness). Reaches this form only.
- Worth another look if: a holding rule that follows from the core, not chosen after sight, shortens more at 109 to 150.

**Card 7.** phi = 1 - exp(-max(g_w,0) T e^{-y/sqrt T}), g_w = -dtau/dy at the wall; busy length min(0.40y, 0.14h)(1-e^{-y/A}); S = max(0, S_b + phi (tau - S_b)). A = 27.82 set on 5186; T = 100 read from data.
- Missing: **no bracket for A** (nor T). The handed A leaves +0.02% at 5186, so both readings ("set" or "none set") give the same states.
- Script against mine: identical on channel, pipe, plate. In E1 and E2 the script uses 1/h for the wall slope; the card's words give 0 and 2/h.
- **Death:** friction too low (shear rises too much) at pipe 361 and channels 109 to 396. Broke: idle patches started in proportion to the wall slope with one life of 100, carried from low to moderate Reynolds number. Reaches this form only.
- Worth another look if: the share of idle area is measured at two Reynolds numbers and is smaller than this law's at 109 to 400.

**Card 8.** z = lowest y with y sqrt|t| = R1 (else where it is largest); b = max(y,z); l = 0.401 y (1-e^{-y sqrt|t(b)|/R1}) min(|t(b)|,1)^0.639 a(b)^0.352. R1 = 25.067 set on 5186 (24 to 27).
- Codable: yes. Script against mine: identical.
- **Death:** friction too low (shear rises too much) at pipes 361, 550; the three W2 flows and channels 396, 643 hold. Broke: stress and area read at the holding height, with these borrowed powers, in pipes at moderate Reynolds number. I can't say which part. Reaches this form only.
- Worth another look if: the area part is derived and gives less shortening in pipes at 361 to 550 with channels unchanged.

## Step 3: the pipe term switched off

Change from the law as handed to the law without the term, at the four pipes' Re_tau: change in S at y+ 5, 15, 40 and in U_b, all in %.

| card, term | pipe 181 | pipe 361 | pipe 550 | pipe 1000 |
|---|---|---|---|---|
| 1, area factor a | -1.356, -4.323, -3.379; U_b -2.598 | -0.745, -2.185, -1.960; U_b -1.675 | -0.509, -1.457, -1.374; U_b -1.360 | -0.292, -0.820, -0.811; U_b -1.078 |
| 2, load off (channel's p = 1/R) | -1.122, -6.384, -7.807; U_b -3.828 | -0.431, -2.113, -2.527; U_b -1.378 | -0.235, -1.111, -1.322; U_b -0.758 | -0.103, -0.476, -0.564; U_b -0.343 |
| 2, weight chi only (chi = 1) | +2.339, +18.096, +23.775; U_b +10.764 | +1.019, +5.473, +6.662; U_b +3.564 | +0.554, +2.743, +3.292; U_b +1.872 | +0.235, +1.106, +1.316; U_b +0.799 |
| 3, area a^0.704 | -0.173, -2.377, -7.950; U_b -2.945 | -0.089, -1.194, -3.861; U_b -2.500 | -0.059, -0.785, -2.509; U_b -2.307 | -0.033, -0.432, -1.369; U_b -2.096 |
| 4, load zero beyond R (off: mirrored) | -0.000, -0.001, -0.005; U_b -0.019 | -0.000, -0.000, -0.000; U_b -0.002 | -0.000, -0.000, -0.000; U_b -0.001 | +0.000, +0.000, +0.000; U_b -0.000 |
| 6, area ratio in the share | -1.696, -9.658, -0.010; U_b -4.054 | -0.945, -4.848, -0.004; U_b -1.884 | -0.641, -3.180, -0.002; U_b -1.173 | -0.363, -1.748, -0.001; U_b -0.599 |
| 8, area a^0.352 | -0.774, -4.328, -7.951; U_b -3.706 | -0.429, -2.079, -3.862; U_b -2.833 | -0.290, -1.346, -2.509; U_b -2.511 | -0.164, -0.733, -1.369; U_b -2.201 |
| 5, 7 | no pipe term: the channel's law in a pipe | | | |

Card 4's pipe term changes S by at most 0.005% and U_b by at most 0.019%: in effect it is the channel's law in a pipe. Cards 1, 2, 3, 6, 8 have terms that act. Card 2 can be read two ways (the whole load, or the weight alone); both are given.

## Step 7: thought experiments (information)

Mean ln(S / S at 5186) over y+ 10 to 40. Grid doubling changes each by less than 2e-6.

| card | E1 | E2 | E3 |
|---|---|---|---|
| 1 | +0.022 | +1.318 (laminar: no lowest birth) | +0.052 |
| 2 | +0.014 | +0.346 | -0.008 |
| 3 | -0.001 | +0.122 | +0.008 |
| 4 | +0.007 | +0.319 | +0.042 |
| 5 | -0.002 | no turbulent solution | +0.005 |
| 6 | -0.002 | +0.170 | +0.055 |
| 7 | -0.005 | +0.077 | +0.005 |
| 8 | -0.002 | +0.315 | +0.010 |
| control | +0.016 | -0.236 | -0.014 |

The scripts of cards 1, 2 and 7 give other E1 and E2 values (+0.216/-0.042, +0.207/-0.051, +0.230/-0.068) because they use the channel's linear stress or slope 1/h whatever stress is passed. The values above follow the card texts. Cards 3, 4, 5, 6, 8: script and mine agree (within 0.0005).

## Step 6: the author's number moved (information, not a line)

Examiner's code only, same search and bands. "dead -/+" is outside the bracket (friction too low / too high). "not run": the guard stopped a solve near a row, or there is no solution. A moved constant was not held to the card's bracket; all the reset values lie inside it where one is stated.

**Card 1: floor threshold / A.** Constant after the move: x1.5 31.3113, /1.5 31.4716.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | +1.571% held |
| W1 pipe 550 | dead -2.3% | +0.835% held |
| W1 pipe 1000 | -0.558% held | +1.192% held |
| W2 pipe 181 | dead -3.3% | dead +3.3% |
| W2 channel 109 | dead -3.3% | dead +3.3% |
| W2 channel 150 | not run | +2.886% undecided |
| W6 channel 298 | dead -2.3% | -0.491% held |
| W6 channel 396 | dead -2.3% | -0.597% held |
| W6 channel 643 | -2.112% undecided | -0.188% held |
| W4 plate 252 | +0.0742 dead | +0.0311 undecided |
| W4 plate 359 | +0.0555 dead | +0.0338 undecided |

**Card 2: linear load coefficient.** Constant after the move: x1.5 26.139, /1.5 26.2846.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | +0.501% held |
| W1 pipe 550 | -0.761% held | +1.152% held |
| W1 pipe 1000 | +1.128% held | +2.158% undecided |
| W2 pipe 181 | dead -3.3% | -0.856% held |
| W2 channel 109 | dead -3.3% | dead -3.3% |
| W2 channel 150 | not run | dead -3.3% |
| W6 channel 298 | dead -2.3% | -1.880% undecided |
| W6 channel 396 | dead -2.3% | -1.125% held |
| W6 channel 643 | -1.281% held | -0.029% held |
| W4 plate 252 | -0.0071 held | -0.0055 held |
| W4 plate 359 | +0.0117 held | +0.0133 held |

**Card 3: power on the tension.** Constant after the move: x1.5 none, /1.5 none.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | +2.046% undecided |
| W1 pipe 550 | dead -2.3% | +1.184% held |
| W1 pipe 1000 | dead -2.3% | +1.322% held |
| W2 pipe 181 | -0.363% held | dead +3.3% |
| W2 channel 109 | +0.534% held | dead +3.3% |
| W2 channel 150 | dead -3.3% | dead +3.3% |
| W6 channel 298 | dead -2.3% | dead +2.3% |
| W6 channel 396 | dead -2.3% | dead +2.3% |
| W6 channel 643 | dead -2.3% | dead +2.3% |
| W4 plate 252 | +0.0231 undecided | +0.0106 held |
| W4 plate 359 | +0.0284 undecided | +0.0222 undecided |

**Card 4: width L.** Constant after the move: x1.5 23.8311, /1.5 23.8884.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | +1.761% undecided | dead +2.3% |
| W1 pipe 550 | +2.017% undecided | dead +2.3% |
| W1 pipe 1000 | dead +2.3% | dead +2.3% |
| W2 pipe 181 | dead +3.3% | dead +3.3% |
| W2 channel 109 | dead -3.3% | +2.847% undecided |
| W2 channel 150 | dead -3.3% | -0.286% held |
| W6 channel 298 | dead -2.3% | -1.229% held |
| W6 channel 396 | dead -2.3% | -0.859% held |
| W6 channel 643 | -0.849% held | -0.019% held |
| W4 plate 252 | +0.0472 undecided | +0.0233 undecided |
| W4 plate 359 | +0.0392 undecided | +0.0282 undecided |

**Card 5: band upper end.** Constant after the move: x1.5 29.2287, /1.5 29.1941.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | dead -2.3% |
| W1 pipe 550 | dead -2.3% | dead -2.3% |
| W1 pipe 1000 | -1.461% held | -1.650% held |
| W2 pipe 181 | -1.289% held | dead -3.3% |
| W2 channel 109 | dead -3.3% | not run (no solution) |
| W2 channel 150 | not run | not run |
| W6 channel 298 | dead -2.3% | dead -2.3% |
| W6 channel 396 | dead -2.3% | dead -2.3% |
| W6 channel 643 | -1.953% undecided | dead -2.3% |
| W4 plate 252 | +0.0210 undecided | +0.0103 held |
| W4 plate 359 | +0.0271 undecided | +0.0209 undecided |

**Card 6: holding height.** Constant after the move: x1.5 0.4183, /1.5 0.4188.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | dead +2.3% |
| W1 pipe 550 | dead -2.3% | dead +2.3% |
| W1 pipe 1000 | +0.410% held | dead +2.3% |
| W2 pipe 181 | dead -3.3% | dead +3.3% |
| W2 channel 109 | dead -3.3% | dead +3.3% |
| W2 channel 150 | dead -3.3% | dead +3.3% |
| W6 channel 298 | -2.010% undecided | +2.271% undecided |
| W6 channel 396 | -0.976% held | +1.497% held |
| W6 channel 643 | +0.149% held | +1.013% held |
| W4 plate 252 | +0.0747 dead | +0.0244 undecided |
| W4 plate 359 | +0.0529 dead | +0.0334 undecided |

**Card 7: patch life T.** Constant after the move: x1.5 27.46, /1.5 28.0078.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | +1.363% held |
| W1 pipe 550 | dead -2.3% | +0.772% held |
| W1 pipe 1000 | dead -2.3% | +1.165% held |
| W2 pipe 181 | dead -3.3% | dead +3.3% |
| W2 channel 109 | dead -3.3% | dead +3.3% |
| W2 channel 150 | dead -3.3% | +1.125% held |
| W6 channel 298 | dead -2.3% | -1.006% held |
| W6 channel 396 | dead -2.3% | -0.784% held |
| W6 channel 643 | dead -2.3% | -0.036% held |
| W4 plate 252 | -0.0229 undecided | -0.0085 held |
| W4 plate 359 | -0.0030 held | +0.0113 held |

**Card 8: holding number / R1.** Constant after the move: x1.5 24.9988, /1.5 25.102.

| line, condition | x1.5 | /1.5 |
|---|---|---|
| W1 pipe 361 | dead -2.3% | -1.400% held |
| W1 pipe 550 | dead -2.3% | -1.716% undecided |
| W1 pipe 1000 | dead -2.3% | -1.113% held |
| W2 pipe 181 | dead -3.3% | +2.694% held |
| W2 channel 109 | dead -3.3% | dead +3.3% |
| W2 channel 150 | not run | +1.122% held |
| W6 channel 298 | dead -2.3% | -0.667% held |
| W6 channel 396 | dead -2.3% | -0.445% held |
| W6 channel 643 | -1.311% held | +0.210% held |
| W4 plate 252 | +0.0389 undecided | +0.0163 held |
| W4 plate 359 | +0.0361 undecided | +0.0251 undecided |
## What I didn't check, and where I was unsure

- No card's claims about far-wall behaviour, frames, thin cylinders or zero wall stress beyond W3. No outer profile, no centre velocity.
- Card 4's sensitivity to its far-end domain and Card 5's to the root search interval were not varied.
- The data themselves: not checked against a second source. Data uncertainty is not propagated.
- Step 6 rests on one code.
- The plate laws are evaluated directly on the station's stress (no channel or pipe solve, and the row guard has no plate problem).
- Readings chosen: ALIVE = no dead condition; W4's "same for data" as above; card 2's J in forced flows; card 1's plate upper limit (both given); card 5 on W3 (see summary).

## Solves and files

- About 2120 channel and pipe solves by `starter.solve` (script, mine, both grids, searches, resets, moved numbers), plus 102 evaluations of the thought experiments. The guard stopped 5 solves, all in step 6; none in a line condition. A few step-6 solves of card 5 gave no solution.
- Up to three single-threaded processes at once, as my prompt allowed (the brief says two).
- Opened beyond the folder: `tools/b1d_row_guard.py` (read); `reports/turbmom_ops/b1d/frozen_inputs.json` (read by the guard only, I did not open it); the Lee-Moser channel 5186, El Khoury pipe and Schlatter-Orlu plate files with the latter two folders' READMEs; `requirements-turbmom.txt`; directory listings of `tools/`, `data/` and `reports/turbmom_ops/`.
- **One slip against the brief:** at the start I ran `git log` on my checkout and saw the title of its head commit ("Exam folder: ..."), and later its author field. No other history.
- The reserved channel numbers are in a file outside the repository; run logs stay outside too, because the guard prints bulk numbers.

## Code

`laws.py` (my laws), `common.py` (step 4a, data), `compare.py` (step 2), `calib.py`, `lines.py`, `w4.py`, `w3.py`, `pipeterm.py`, `moved.py`, `forced.py`, `quadcheck_card1.py`, `quadcheck_card1_c109.py`. Scripts that solve need `EXAM_LOCAL` set to a JSON file `{"ch": {"109": [Re_tau, U_b+, Re_b], ...}}` for channels 109, 150, 298, 396, 643.

---

## Addition, 2026-12-23: W3 redone on the coordinator's reading

The text above is the first report (commit d9bd5f7) and is left as written. This addition replaces its W3 states only. (A later commit, d4ab081, had edited that text in place; this file restores it.)

The note on how W3 is read, sent 17:52 UTC, reached me after my numbers were reported: held only if a finite limit is shown (zero counts); dead only if the stress diverges; no solution in the limit is undecided; a solver that found none is "not run: no solution found". My first report held all eight on boundedness alone (0 <= -uv <= total stress), which is not enough under it.

| card | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| W3, first report | held | held | held | held | held | held | held | held |
| W3, now | held | held | held | **undecided** | **undecided** | held | held | held |

No card's verdict changes and no other line's number or state changes. In the summary table, W3 now belongs among the undecided conditions of cards 4 and 5.

### The limits

Layer: total stress u_tau^2 + P y, unbounded. u_p = (P nu)^(1/3), Y = y u_p/nu, eps = u_tau/u_p -> 0. Each limit is derived on paper and checked with my code at eps = 1e-1 to 1e-5 (`w3_limit.py`).

| card | why | limit of -uv/u_p^2 | state |
|---|---|---|---|
| 1 | birth average v^2 = 1 + 2 p+ M in closed form; Theta -> 0 like eps, but l^2 tau grows like eps^-1/2 | Y (slowly: 9.63 to 9.97 at Y = 10) | held |
| 2 | p = -p+, so the length grows like eps^2 exp(11.25/eps^3) | Y | held |
| 3 | l^2 tau -> m = 0.160801 Y^3 (1-e^{-sqrt(Y^3/635.04)})^2 | Y (sqrt(1+4m)-1)/(sqrt(1+4m)+1) | held |
| 6 | g = 1, K - 1 -> (kappa y+ y+/26)^2 -> 0 | 0 | held |
| 7 | rising stress: no idle patches; l^2 tau ~ eps^2 -> 0 | 0 | held |
| 8 | holding height Z = R1^(2/3) in units nu/u_p; b = max(Y, Z); m = (0.401 Y (1-e^{-Y sqrt(b)/R1}))^2 Y | Y (sqrt(1+4m)-1)/(sqrt(1+4m)+1) | held |
| 4 | see below | not shown | undecided |
| 5 | see below | no solution | undecided |

**Card 6** has a second reading: its section 7 takes y+ with the velocity of the largest stress up to the height, which section 3 does not write into the damping. That gives a finite, non-zero limit instead of 0. Held either way.

**Card 4.** The law uses u_s, the largest sqrt|stress| on the wall normal, which has no finite value on the unbounded layer; the card does not say what replaces it, or in which unit L = 25 is then measured (section 7 says u_s). -uv stays between 0 and the total stress, so nothing diverges. On a column cut off at a chosen height my numbers stay finite but depend on that height (at Y = 10, eps = 0.01: 9.85 for a column of 200 nu/u_p; 9.92, still moving, for 800). That is not the unbounded layer, so no limit is shown. Read with a finite column allowed, it could be called held.

### Card 5: which case it is

**No solution at all**, for the law as handed, and **shown on paper**, not only found by a solver.

- On paper, for eps <= 0.464 (p+ >= 10): on the whole band S(2.5) > 1/4 >= g and tau - S(0.05) > 1/4, so S(tau - S) > tau g for every lambda in the card's [0.05, 2.5], and the income condition has no root there.
- **No profile with zero turbulent stress satisfies it either.** With S = tau (lambda = 0) the production is zero and the integral is minus the integral of tau g, which is not zero. The card says "no turbulent solution" and writes no profile in its place; its section 7 calls zero wall stress "Undefined". (If "no turbulent solution" were meant as "the flow is laminar, -uv = 0", the limit would be zero and W3 held. I don't find that in the card's words.)
- Roots do exist outside the card's interval, one below 0.05 and one above 2.5 (the integral changes sign on both sides). The law excludes them. Had it no upper end, the larger one would be taken.
- A solution inside the interval exists, by scan and bisection with my code and the script's (not a proof), down to eps = 2.115, where lambda reaches 2.5; the scan found none between 2.115 and 0.464. -uv stayed between 0 and the total stress.

Code for this addition: `w3_limit.py`.
