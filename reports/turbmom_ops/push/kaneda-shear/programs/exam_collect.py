"""Collects exam_run.sh's logs. python exam_collect.py checks|answer workdir [out.json]     answer writes the file that push/v3-motion/exam_22/score.py reads (V = 1; V = 3 and bare beside, under other names)"""
import json,re,sys
what,w=sys.argv[1:3];T=("0.8000","1.2000")
def band(n,t): return float(re.search(rf"^{re.escape(t)} u2 \S+ band (\S+)",open(f"{w}/{n}.log").read(),re.M).group(1))
if what=="checks":
    ride=[band("ride_1",t)/band("ride_0",t) for t in T];print("(i) rho_ride at t = .8, 1.2:",*(f"{x:.5f}" for x in ride));t=T[1];s=band("ii_ride",t)/band("ii_pairs_s0",t);ok=True
    f=[abs(band(f"ii_form_{x}1",t)/band(f"ii_form_{x}0",t)-1) for x in "sl"];p=[abs(band(f"ii_pairs_{x}1",t)/band(f"ii_pairs_{x}0",t)-s) for x in "sl"]
    for n,(a,b) in(("|rho_form - 1|",f),("|rho_pairs - ride|",p)): g=b<=a/2 or b<.002;ok&=g;print(f"(ii) {n}: broad hump {a:.5f}, twice as long {b:.5f}, ratio {b/a:.3f} -> {'pass' if g else 'FAIL'}")
    print("ride with the second setting:",f"{s:.5f}","| check (ii):","PASS" if ok else "FAIL: stop, report")
else:
    out={"rho_ride":[band("ride_1",t)/band("ride_0",t) for t in T]}
    def rho(r,c,V,t): return band(f"{r}_{c}_V{V}",t)/band(f"{'R0' if r=='R4' else r}_{c}_V0",t)
    for V in(1,3):
        for c in("form","pairs"):
            R={r:[rho(r,c,V,t) for t in T] for r in("R0","R1","R2","R3","R4")};n=[(abs(R["R0"][i]-R["R1"][i])+abs(R["R1"][i]-R["R2"][i])+abs(R["R1"][i]-R["R3"][i])+abs(R["R0"][i]-R["R4"][i]))/R["R0"][i] for i in(0,1)]
            out[c if V==1 else c+"_V3"]={"rho":R["R0"],"n":n,"E0":[band(f"R0_{c}_V0",t) for t in T],"E1":[band(f"R0_{c}_V{V}",t) for t in T],"runs":R}
        out[f"bare_V{V}"]={"rho":[rho("R0","bare",V,t) for t in T]}
    json.dump(out,open(sys.argv[3],"w"),indent=1)
    for k,v in out.items(): print(k,v if k=="rho_ride" else {a:[round(x,5) for x in b] for a,b in v.items() if a!="runs"})
