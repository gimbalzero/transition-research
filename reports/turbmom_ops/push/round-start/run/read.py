"""The reading. read.py 0: known answers and S = 0 only. read.py: everything. Prints no word when a check is missed or absent.
Finest: W 5, 64 ages, dead. d = |change to W 4| + |change to 32 ages| + |change to linear motion beyond the net|. L = lowest eigenvalue over the start's total, over all waves and times."""
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); only0=len(sys.argv)>1; ok=True
EXPECT=dict(map=5,known=10,second=3,box00=1,box01=1,box10=1,box11=1)
def check(name,good,txt=""):
    global ok; ok&=bool(good); print("  check %-46s %s %s"%(name,"met" if good else "MISSED",txt))
print("Known answers")
for p,n in EXPECT.items():
    f=f"{HERE}/logs/c_{p}.json"; c=json.load(open(f)) if os.path.exists(f) else {}
    check("%s (%d parts)"%(p,n),len(c)==n and all(v[1] for v in c.values()),"" if c else "ABSENT")
check("tau0 there",os.path.exists(f"{HERE}/tau0.json"))
def get(S,W,J,bey,form):
    f=f"{HERE}/saved/S%g_W%d_J%d_%s_%s.npz"%(S,W,J,bey,form)
    if not os.path.exists(f): return None
    r=dict(np.load(f)); r["ok"]=bool(r["finite"]) and r["drift"]<1e-12 and r["cube"]<1e-9; i=int(np.argmin(r["low"])) if r["finite"] else 0; r["L"]=float(r["low"][i]); r["at"]=float(r["t"][i]); r["k"]=tuple(int(x) for x in (sorted(np.abs(r["wave"][i])) if S==0 else r["wave"][i])); return r
def case(S,form):
    q=[get(S,5,64,"dead",form),get(S,4,64,"dead",form),get(S,5,32,"dead",form),get(S,5,64,"lin",form),get(S,3,64,"dead",form)]
    if any(x is None for x in q): check("S %g %s: all five runs there"%(S,form),False,"ABSENT"); return None
    check("S %g %s: finite, exchange sum, cube"%(S,form),all(x["ok"] for x in q),"largest sum %.0e"%max(x["drift"] for x in q)); a=q[0]; ch=[abs(a["L"]-x["L"]) for x in q[1:4]]
    return dict(L=a["L"],d=sum(ch),ch=ch,k=a["k"],at=a["at"],same=a["k"]==q[1]["k"] and a["L"]*q[1]["L"]>0,q=q,below=next((float(t) for t,l in zip(a["t"],a["low"]) if l<=-.001),None))
Ss=(0,) if only0 else (0,1,2,4); C={(S,f):case(S,f) for f in ("free","cap") for S in Ss}
c0=C[0,"free"]; print("S = 0, no cap"); check("control (a): L >= -d, with d <= .001",c0 and c0["L"]>=-c0["d"] and c0["d"]<=.001)
def line(S,c): print("  S %g  L %+.2e at t/tau0 %.2f, wave %s; d %.1e (net %.1e, ages %.1e, beyond %.1e); W 3 %+.2e W 4 %+.2e; same wave and sign at W 4: %s; first <= -.001 at t/tau0 %s"%(S,c["L"],c["at"]/T0,c["k"],c["d"],*c["ch"],c["q"][4]["L"],c["q"][1]["L"],"yes" if c["same"] else "no","none" if c["below"] is None else "%.2f"%(c["below"]/T0)))
if not ok: print("A check is missed or absent. NO WORD."); raise SystemExit(1)
T0=json.load(open(f"{HERE}/tau0.json"))["tau0"]
for f in ("free","cap"):
    print("Form without cap" if f=="free" else "Form with 1c's cap")
    for S in Ss: line(S,C[S,f])
print("How often the cap acts (finest runs): waves in which it ever acts / times at which it acts anywhere / of all waves and pairs of times")
for S in Ss: a=C[S,"cap"]["q"][0]; print("  S %g  %.0f%% / %.0f%% / %.1f%%"%(S,100*a["cap_waves"],100*a["cap_times"],100*a["cap_pairs"]))
if only0: print("S = 0 read; no word belongs to it."); raise SystemExit
print("1c without cap, same net, no line")
for S in Ss:
    a=get(S,5,64,"dead","1c"); i=None if a is None else np.argmax(a["low"]<=-.001); print("  S %g  "%S+("ABSENT" if a is None else "NOT FINITE" if not a["finite"] else "L %+.2e at t/tau0 %.2f, wave %s; first <= -.001 at t/tau0 %s"%(a["L"],a["at"]/T0,a["k"],"%.2f"%(a["t"][i]/T0) if a["low"][i]<=-.001 else "none")))
sh=[C[S,"free"] for S in Ss[1:]]; bad=[S for S in Ss[1:] if C[S,"free"]["L"]<=-.001 and abs(C[S,"free"]["L"])>=3*C[S,"free"]["d"] and C[S,"free"]["same"]]
print("WORD, no cap:","Without cap the form gives impossible averages also from a round start in shear, on this net. (S = %s)"%", ".join("%g"%s for s in bad) if bad else
  "None found from this round start, to 2 tau0, at these shears. That proves nothing." if all(c["L"]>=-c["d"] and c["d"]<=.001 for c in sh) else "Not settled; no word.")
bad=[S for S in Ss[1:] if C[S,"cap"]["L"]<=-.001 and abs(C[S,"cap"]["L"])>=3*C[S,"cap"]["d"]]
print("WORD, with cap:","Even with the cap this start gives impossible averages on this net. (S = %s)"%", ".join("%g"%s for s in bad) if bad else "With the cap none found. No proof.")
