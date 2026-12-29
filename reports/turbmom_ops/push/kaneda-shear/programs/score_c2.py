"""C2 (lines.md), as frozen. python score_c2.py rundir [value(.8) value(1.6)]     without values: answers and numerical errors only.
Run files: <who>_<run>.log, who = form, pairs, linear; run = R0..R5."""
import sys,re,math
d=sys.argv[1];T=("0.8000","1.6000");E=(3.8,4.2)
def sig(w,r):
    t=open(f"{d}/{w}_{r}.log").read();v=[]
    for x in T: v.append(float(re.search(rf"^{re.escape(x)} u2 \S+ sigma (\S+)",t,re.M).group(1)))
    low=min(float(x) for x in re.findall(r"lowest U (\S+)",t));return v,low
A={}
for w in("form","pairs","linear"):
    R={r:sig(w,r)[0] for r in("R0","R1","R2","R3","R4","R5")};low=min(sig(w,r)[1] for r in R)
    n=[100*(abs(R["R1"][i]-R["R2"][i])+abs(R["R0"][i]-R["R3"][i])+abs(R["R4"][i]-R["R5"][i]))/abs(R["R0"][i]) for i in(0,1)]
    ok=all(math.isfinite(x) for v in R.values() for x in v);A[w]=(R["R0"],n,ok);print(f"{w:7s} sigma(.8) {R['R0'][0]:.6f} sigma(1.6) {R['R0'][1]:.6f} | n {n[0]:.3f} {n[1]:.3f} % | lowest U {low:.1e}"+("" if ok else " NOT FINITE"))
if len(sys.argv)>3:
    D=[float(x) for x in sys.argv[2:4]];dv={w:[100*(A[w][0][i]/D[i]-1) for i in(0,1)] for w in A};L=lambda w,i:2*E[i]+A[w][1][i];F=lambda w,i:3*E[i]+A[w][1][i]
    lin=[abs(dv["linear"][i])>L("linear",i) for i in(0,1)]
    for w in("form","pairs"):
        out=[abs(dv[w][i])>L(w,i) for i in(0,1)];far=[abs(dv[w][i])>F(w,i) for i in(0,1)]
        v="NO WORD (not converged)" if max(A[w][1])>2 or not A[w][2] else "MISS" if all(out) or any(far) else "NO WORD (edge)" if any(out) else ("NONE SEEN at t = "+", ".join(t for t,l in zip((".8","1.6"),lin) if l)) if any(lin) else "NO WORD (no teeth)"
        print(f"{w}: d {dv[w][0]:+.1f} {dv[w][1]:+.1f} %, limits {L(w,0):.1f} {L(w,1):.1f}, far {F(w,0):.1f} {F(w,1):.1f} -> {v}")
    print(f"linear: d {dv['linear'][0]:+.1f} {dv['linear'][1]:+.1f} %")
    for i in(0,1):
        f,p=A["form"][0][i],A["pairs"][0][i];m=(f+p)/2;g=2*E[i]/100*D[i]+(A["form"][1][i]*f+A["pairs"][1][i]*p)/100;print(f"t = {(.8,1.6)[i]}: nearer:",("pairs" if (D[i]-m)*(p-m)>0 else "form") if abs(D[i]-m)>g else "can't be told")
