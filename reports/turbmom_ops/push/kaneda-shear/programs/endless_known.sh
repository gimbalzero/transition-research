#!/usr/bin/env bash
# All known answers of endless.cpp, rebuilt and rerun. None of these runs the form on version 10's flow. usage: endless_known.sh workdir   (about 3 core minutes)
set -e; w=$1; here=$(cd "$(dirname "$0")" && pwd); mkdir -p "$w"; F="-O3 -march=native -fopenmp -ffast-math -std=c++17"; g++ $F -o "$w/endless" "$here/endless.cpp"; g++ $F -o "$w/endless_test" "$here/endless_test.cpp"; cd "$here"
echo "# 2. linear motion, version 10's start (mode 1): .1314 .2180 .2744 .3100"; "$w/endless" .03 .5 28 .05 1.6 "$w/x" 1 | grep " u2 " | grep -E "^(0.4|0.8|1.2|1.6)000"
echo "# 3. exchange sum over what is turned over; made-up start U ~ k^2 exp(-k^2), viscosity .05, dk .4, 16 sizes, step .05"; "$w/endless" .05 .4 16 .05 .8 "$w/x" 0 0 0 1 | grep " u2 "
echo "# 3. equal sharing, no viscosity, density .001 in 15 sizes of .7, step .1: u2 must stay (the sum's ratio is rounding over rounding here)"; "$w/endless" 0 .7 15 .1 .4 "$w/x" 0 .001 | grep " u2 "
echo "# 4. own terms, very weak start"; python endless_second.py "$w/endless"
echo "# 5. published equations, our terms off"; python endless_outside.py "$w/endless_test"
echo "# 6. all terms on, against the judge's full tensors at finite shear (judge_endless/full_tensors.py), viscosity .07 and .5"; cd judge_endless; for n in ".07 1,3,6" ".5 2,6"; do set -- $n; python full_tensors.py $1 "$w/endless_test" $2 > "$w/ft"; echo "viscosity $1, waves $2: largest relative difference: $(python summary.py "$w/ft")"; done
echo "# 6b. a program with waves held still in the exchange only (judge's mutant): must fail 6"; mkdir -p "$w/m"; cp ../endless.cpp ../endless_test.cpp "$w/m/"; python - "$w/m/endless.cpp" <<'P'
import sys;p=sys.argv[1];s=open(p).read();a="if(wr>0){Cf(im,t,r,cp);";b="X2+=2*wr*wt*f.k2;}";assert s.count(a)==1 and s.count(b)==1
s=s.replace(a,"if(wr>0){double sw=shiftw;shiftw=0;Vec kt=kw.at(tt),kr=kw.at(rt),mr=mw.at(rt);Mat Pt=kw.proj(tt),Gm=mw.op(tt,rt,g[0][o],g[1][o],g[2][o],g[3][o]),Cq=qw.op(tt,rt,c[0],c[1],c[2],c[3]);Cf(im,t,r,cp);").replace(b,b[:-1]+"shiftw=sw;}");open(p,'w').write(s)
P
g++ $F -fno-openmp -o "$w/m/t" "$w/m/endless_test.cpp"; python full_tensors.py .07 "$w/m/t" 1,3,6 > "$w/ft"; echo "mutant: largest relative difference: $(python summary.py "$w/ft")"
echo "# 7. sigma by size, linear motion, t = .8: own full tensors, then the program at dk .5, .25, .125"; cd ..; python endless_sizes.py; for d in ".5 28" ".25 56" ".125 112"; do set -- $d; "$w/endless" .03 $1 $2 .05 .8 "$w/x" 1 | grep "^S 0.8" | tr ' ' '\n' | grep -E "^(1.5|2.5|3.5|5.5):" | paste -sd' '; done
