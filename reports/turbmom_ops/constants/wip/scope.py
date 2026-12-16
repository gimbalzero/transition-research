SG = "src/turbmom/sigma.py"
NUM = "src/turbmom/numerics.py"
SCAN = [f"{SG}:<module>.CONST", "src/turbmom/principle.py:<module>.CONST", f"{SG}:<module>._WAKE_A",
        f"{SG}:H", f"{SG}:length", f"{SG}:edges", f"{SG}:edges.one_side",
        f"{SG}:parallel", f"{SG}:parallel._nut",
        f"{SG}:march", f"{SG}:march.nut_loc", f"{SG}:march.geometry", f"{SG}:_scales",
        f"{SG}:similarity", f"{SG}:_shoot_f", f"{SG}:_shoot_f.rhs",
        f"{SG}:tri", f"{SG}:fv", f"{SG}:face_K", f"{SG}:diff_coeffs", f"{SG}:upwind",
        f"{NUM}:cap", f"{NUM}:loop", f"{NUM}:save", f"{NUM}:take_init", f"{NUM}:interp"]
OTHER = "belongs only to another closure ({}); the Principle column runs closure 'principle' (scorecard.MODELS['principle'] = path 'sigma', closure 'principle')"
OPT = "option off on the scored path: {}; the Principle model passes no const, fe, init or recorder, and the scorecard sets none for it"
REC = "R106 loop recorder (numerics.loop returns None unless numerics.reset(record=True)); never active in a scored run, and it only records"
EX = []
def ex(unit, reason, **kw):
    EX.append(dict(kw, **{"in": f"{SG}:{unit}", "reason": reason}))
# parallel
ex("parallel", OPT.format("Result 73 adverse-gradient damping, const Bp_adv"), **{"if": "(const or {}).get('Bp_adv')"})
for c in ("region_front", "region", "sigma", "carried"):
    ex("parallel", OTHER.format(c), **{"if": f"closure == '{c}'"})
ex("parallel", REC, **{"if": "lr is not None", "k": "all"})
ex("parallel", OPT.format("R106 warm start (numerics.take_init returns None by default)"), **{"if": "init is not None"})
ex("parallel._nut", OPT.format("Result 57 finite-eddy law, fe"), stmt="U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])")
ex("parallel._nut", OPT.format("Result 57 finite-eddy law, fe"), stmt='return _FE.nut_fe(y, U, l, kap, fe, "wall", fe_hi)')
# march
ex("march.nut_loc", OPT.format("Result 57 finite-eddy law, fe"), stmt='return _FE.nut_fe(y, u, l, k_["kappa"], fe, fe_lo, "const")')
ex("march.geometry", OPT.format("Result 73/81 adverse-gradient damping and lag, const Bp_adv, Cp_lag"), **{"if": "lower == 'wall' and k_.get('Bp_adv') and pg and dx"})
ex("march.geometry", OPT.format("Result 82 outer length, const lam_dw"), **{"if": "lower == 'wall' and k_.get('lam_dw') and (Yhi is not None)"})
ex("march.geometry", OPT.format("Result 84 outer forms, const outer84"), **{"if": "lower == 'wall' and k_.get('outer84') and (Yhi is not None)"})
ex("march.geometry", "axisymmetric march: no scored row of the Principle calls sigma.march with axisym=True (the round jet is scored by sigma.similarity, whose rb is registered)", **{"if": "axisym"})
ex("march", "axisymmetric march: no scored row of the Principle calls sigma.march with axisym=True", **{"if": "axisym", "k": "all"})
for c in ("region", "region_front", "komega", "sa", "sigma", "carried"):
    ex("march", OTHER.format(c), **{"if": f"closure == '{c}'", "k": "all"})
ex("march", OTHER.format("region, region_front"), **{"if": "closure in ('region', 'region_front')", "k": "all"})
ex("march", OTHER.format("komega (the final else of the Picard closure chain)"), **{"if": "closure == 'sa'", "part": "else", "k": 2})
ex("march", REC, **{"if": "lr is not None", "k": "all"})
ex("march", OPT.format("Result 105 per-step diagnostics, diag"), **{"if": "diag", "k": "all"})
ex("march", OPT.format("Result 105 per-step diagnostics, diag"), **{"if": "diag and lower == 'wall'"})
ex("march", OPT.format("verbose printing"), stmt="if verbose and step % 50 == 0:")
# similarity
ex("similarity", OPT.format("R106 warm start"), **{"if": "init is not None"})
ex("similarity", OPT.format("D55 check F1, ns_src"), **{"if": "ns_src is not None"})
ex("similarity", OTHER.format("carried"), **{"if": "closure == 'carried' and S_old is not None"})
for c in ("region_front", "region", "sigma", "carried", "kl", "sa", "komega"):
    ex("similarity", OTHER.format(c), **{"if": f"closure == '{c}'", "k": "all"})
ex("similarity", OTHER.format("komega (the final else of the closure chain)"), **{"if": "closure == 'sa'", "part": "else", "k": 0})
ex("similarity", REC, **{"if": "lr is not None", "k": "all"})
ex("similarity", REC, **{"if": "lb is not None"})
ex("similarity", OPT.format("verbose printing"), stmt="if verbose and it % 50 == 0:")
ex("_shoot_f", OPT.format("Result 91 normal-stress term, ns (None unless closure 'kl' with cn, or ns_src)"), **{"if": "ns is None", "part": "else"})
ex("face_K", "arithmetic face mean: option of the transported closures (Result 53, mean='arithmetic'); the Principle's momentum and every call on its path use the default harmonic mean", **{"if": "mean == 'arithmetic'"})
