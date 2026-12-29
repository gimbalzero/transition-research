"""Largest relative difference in full_tensors.py's output, averages (rel [..]) and memory (rel x) apart. python summary.py file"""
import re,sys
t=open(sys.argv[1]).read();R=[float(x) for b in re.findall(r"rel \[([^\]]*)\]",t) for x in b.split()];G=[float(x) for x in re.findall(r"rel ([0-9][0-9.e+-]*)",t)]
assert R and G; print(f"averages {max(R):.1e} ({len(R)} numbers), memory {max(G):.1e} ({len(G)})")
