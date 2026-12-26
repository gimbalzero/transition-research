"""K7: program (coarse net, limit of 4 and 8 steps, k7_limit.log) against the second hand (level b, numbers.md).  Off, in per cent of the second hand's value"""
import re
import sys

D = __file__.rsplit("/checks/", 1)[0]
num = lambda s: complex(s.replace("i", "j").replace(" ", ""))
sec = {"on": {}, "off": {}, "h": {}}
kind = None
for l in open(D + "/second_hand/numbers.md"):
    if l.startswith("## T3"):
        kind = "on"
    elif kind and l.startswith("Without the cap"):
        kind = "off"
    elif kind and "<1,h 1>" in l:
        kind = "h"
    elif kind and re.match(r"\| \d", l):
        c = [a.strip() for a in l.strip().strip("|").split("|")]
        sec[kind][float(c[0]), float(c[1])] = [num(a) for a in c[2:]]
txt = open(sys.argv[1] if len(sys.argv) > 1 else D + "/checks/k7_limit.log").read()
last = txt[txt.index("4 and 8 steps"):]
on = {(float(a), float(b)): [num(x) for x in v.split()] for a, b, v in re.findall(r"cap on, t (\S+) age (\S+): (.*?)   \(moves", last)}
full = open(D + "/checks/k7.log").read()
fine = full[full.index("steps 4;"):]
fine = fine[:fine.index("steps 8;")]                                     # the coarse net only: k7.log goes on with 8 steps and the finer net   # # h and the march without cap: 4 steps, from k7.log
off = {(float(a), float(b)): [num(x) for x in re.findall(r"\(f\d,f\d\) (\S+)", v)] for a, b, v in re.findall(r"cap off, t (\S+) age (\S+): (.*?)  trace", fine)}
h = {(float(a), float(b)): [num(x) for x in re.findall(r"<f\d> (\S+)", v)] for a, b, v in re.findall(r"^h t (\S+) age (\S+): (.*?)   \[", fine, re.M)}
pc = lambda a, b: 100 * abs(a - b) / abs(b)
for name, mine, k, m in (("G R G^H cap on  (11 22 33 55 13 23)", on, "on", 6), ("G R G^H cap off (11 22 33 55 13 23)", off, "off", 6), ("<f,h f> (1 2 3 5)", h, "h", 4)):
    print(name)
    for key in sorted(sec[k]):
        print("  t %.1f age %.1f: " % key + " ".join(f"{pc(a, b):5.1f}" for a, b in zip(mine[key][:m], sec[k][key][:m])))
print("cap taken so far: program / second hand")
for key in sorted(sec["h"]):
    print("  t %.1f age %.1f: " % key, on[key][7].real, sec["h"][key][4].real)
print("must miss: program without the cap against the second hand with it")
for key in sorted(sec["on"]):
    print("  t %.1f age %.1f: " % key + " ".join(f"{pc(a, b):5.1f}" for a, b in zip(off[key], sec["on"][key])))
