import sys, gzip, struct, numpy as np
src, dst = sys.argv[1], sys.argv[2]
op = gzip.open if src.endswith('.gz') else open
with op(src,'rt') as f: toks = f.read().split()
ng = int(toks[0]); assert ng==1
ni,nj,nk = map(int,toks[1:4])
d = np.array(toks[4:],dtype=np.float64)
assert d.size==3*ni*nj*nk, (d.size, ni,nj,nk)
def rec(b): return struct.pack('i',len(b))+b+struct.pack('i',len(b))
with open(dst,'wb') as o:
    o.write(rec(struct.pack('i',ng)))
    o.write(rec(struct.pack('3i',ni,nj,nk)))
    o.write(rec(d.astype('<f8').tobytes()))
x=d[:ni*nj*nk].reshape(nk,nj,ni); y=d[ni*nj*nk:2*ni*nj*nk].reshape(nk,nj,ni); z=d[2*ni*nj*nk:].reshape(nk,nj,ni)
print(dst,ni,nj,nk,'x range',x.min(),x.max(),'y',y.min(),y.max(),'z',z.min(),z.max())
