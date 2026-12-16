import sys, json
sys.path.insert(0, "/tmp/claude-0/s/727961976033/scratchpad"); sys.path.insert(0, "tools")
import scope, constants as C
reg = dict(scan=scope.SCAN, exclusions=scope.EX)
errs = []
sites, calls, names = C.collect_sites(reg, errs, "p")
print("\n".join(errs)); print(len(sites))
for s in sites: print(s)
for r, c in calls.items(): print("CALLS", r, sorted(c))
for r, c in names.items(): print("NAMES", r, sorted(c))
