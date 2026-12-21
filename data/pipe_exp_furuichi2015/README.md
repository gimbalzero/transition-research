# Hi-Reff pipe friction factor (AIST, NMIJ): the authors' fit

N. Furuichi, Y. Terao, Y. Wada & Y. Tsuji (2015), Skin friction factor and mean velocity profile measured in
high-Reynolds-number turbulent pipe flow, 15th European Turbulence Conference, Delft,
https://torroja.dmt.upm.es/congresos/etc_15/proceedings/documents/149.pdf (page 2). Water facility, another group and
another facility than the Princeton Superpipe.

1/sqrt(lambda) = [log10(Re_D sqrt(lambda)) - 8 sqrt(2) (a+/x) (log10(a+/x) + log10(4 sqrt(2)))] / (2 sqrt(2) kappa
log10(e)) + C, with x = Re_D sqrt(lambda). Constants in `furuichi2015_fit.csv`, stated for Re_D > 2.0e5; the data
reach 1.8e7. Stated uncertainty of lambda 0.86 to 0.90%. Check: at Re_D 1.03e7 the fit is 5.5% below the Superpipe
value; the paper says about 6% below McKeon at 1e7. Used by `validation/turbmom_b1d_bands.py`.
