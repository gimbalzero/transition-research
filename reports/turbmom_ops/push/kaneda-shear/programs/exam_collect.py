"""Collects exam_run.sh's logs. python exam_collect.py checks|ride|answer workdir [out.json]     answer writes the file that push/v3-motion/exam_22/score.py reads from a2adae40f on: raw band energies, V = 0 and 1; prints V = 3 and bare"""
import json,re,sys
what,w=sys.argv[1:3];T=("0.8000","1.2000")
def band(n,t): return float(re.search(rf"^{re.escape(t)} u2 \S+ band (\S+)",open(f"{w}/{n}.log").read(),re.M).group(1))
if what=="checks":
    t=T[1];s=band("ii_ride",t)/band("ii_pairs_s0",t);ok=True
    f=[abs(band(f"ii_form_{x}1",t)/band(f"ii_form_{x}0",t)-1) for x in "sl"];p=[abs(band(f"ii_pairs_{x}1",t)/band(f"ii_pairs_{x}0",t)-s) for x in "sl"]
    for n,(a,b) in(("|rho_form - 1|",f),("|rho_pairs - ride|",p)): g=b<=a/2 or b<.002;ok&=g;print(f"(ii) {n}: broad hump {a:.5f}, twice as long {b:.5f}, ratio {b/a:.3f} -> {'pass' if g else 'FAIL'}")
    print("ride with the second setting:",f"{s:.5f}","| check (ii):","PASS" if ok else "FAIL: stop, report")
elif what=="ride": print("(i) rho_ride at t = .8, 1.2:",*(f"{band('ride_1',t)/band('ride_0',t):.5f}" for t in T))
else:
    R=("R0","R1","R2","R3","R4");raw=lambda r,c,V:[band(f"{'R0' if r=='R4' and V==0 else r}_{c}_V{V}",t) for t in T]          # R4 has no carriers at V = 0: the same run as R0
    out={c:{r:{f"V{V}":raw(r,c,V) for V in(0,1)} for r in R} for c in("form","pairs")};out["ride"]=[band("ride_1",t) for t in T]
    json.dump(out,open(sys.argv[3],"w"),indent=1);print("beside, for the log only: band energy at t = .8, 1.2")
    for c in("form","pairs"):
        for r in R: print(c,r,"V = 3:",raw(r,c,3))
    for V in(0,1,3): print(f"bare R0 V = {V}:",raw("R0","bare",V))
