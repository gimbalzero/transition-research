import struct, numpy as np
def records(fn):
    b=open(fn,'rb').read(); o=0; out=[]
    while o<len(b):
        n=struct.unpack('i',b[o:o+4])[0]; out.append(b[o+4:o+4+n]); o+=n+8
    return out
def read_restart(fn,jdim,kdim,idim=2):
    r=records(fn); n=(jdim-1)*(kdim-1)*(idim-1)*5*8
    for rec in r:
        if len(rec)==n:
            q=np.frombuffer(rec,'<f8').reshape(5,idim-1,kdim-1,jdim-1)  # l,i,k,j (fortran j fastest)
            return q  # primitive: rho,u,v,w,p
    raise RuntimeError('q record not found: sizes %s'%[len(x) for x in r])
