import sys,re
# usage: gen_inp.py model(sa|sst) jdim kdim mseq ncyc_list(comma, coarse->fine) outfile
model,jdim,kdim,mseq,ncyc,out = sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5].split(','),sys.argv[6]
tmpl='/tmp/claude-0/s/755704392552/scratchpad/cfl3d/downloads/tmr/FlatPlate/%s/cfl3d_typical.inp'%('SA' if model=='sa' else 'SST')
L=open(tmpl).read().split('\n')
jw=(jdim-1)*96//544+1   # 97 on 545, 49 on 273, 25 on 137, 13 on 69
assert len(ncyc)==mseq
o=[];i=0
while i<len(L):
    l=L[i]
    if l.strip().startswith('IDIM    JDIM'):
        o+= [l,'      02%8d%8d'%(jdim,kdim)]; i+=2; continue
    if l.strip().startswith('ILAMLO'):
        o+= [l,'         1         2         1%10d         1%10d'%(jw,kdim)]; i+=2; continue
    if l.strip().startswith('K0:'):
        o+= [l,'         1         1      1001         0         0         1%10d         0'%jw,
             '         1         2      2004         0         0%10d%10d         2'%(jw,jdim)]; i+=3; continue
    if l.strip().startswith('NCG       IEM'):
        o+= [l, '%10d'%(mseq-1)+L[i+1][10:]]; i+=2; continue
    if l.strip().startswith('MSEQ    MGFLAG'):
        o+= [l,'%10d         1         0         0        02'%mseq]; i+=2; continue
    if l.strip().startswith('NCYC    MGLEVG'):
        o.append(l)
        for k in range(mseq):
            lev=k+1
            mg=min(lev,3) if k>0 else 1
            o.append('%10d%10d        00       000'%(int(ncyc[k]),mg))
        i+=6; continue
    if l.strip().startswith('MIT1'):
        o.append(l)
        for k in range(mseq): o.append('        01        01        01        01        01         1         1        1')
        i+=6; continue
    o.append(l); i+=1
open(out,'w').write('\n'.join(o))
