"""Exam 22, second-coder check: round.cpp (dk .025, 560 sizes, step .025) against Birger's finest run, flow C without carriers. python compare_second.py form.log pairs.log ; pass: every line within .1%"""
import re,sys
B={"form":{"0.4000":(.737133,None),"0.8000":(.491925,.449778),"1.2000":(.328253,.291144),"1.6000":(.232001,None)},"pairs":{"0.4000":(.741386,None),"0.8000":(.515974,.477014),"1.2000":(.361608,.326303),"1.6000":(.262985,None)}}   # report_2.md
bad=0
for c,f in zip(("form","pairs"),sys.argv[1:3]):
    t=open(f).read()
    for k,v in B[c].items():
        m=re.search(rf"^{re.escape(k)} u2 (\S+) band (\S+)",t,re.M)
        for n,x,y in zip(("u2  ","band"),map(float,m.groups()),v):
            if y: d=100*(x/y-1);bad+=abs(d)>.1;print(c,k,n,f"round {x:.6f} second {y:.6f} {d:+.3f}%","" if abs(d)<=.1 else "OVER")
print("all within .1%" if not bad else f"NOT PASSED: {bad} over .1%")
