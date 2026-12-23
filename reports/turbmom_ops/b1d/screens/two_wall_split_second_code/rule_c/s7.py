from c import *
print("compare with Felix, Re 2000")
for to in (0.99,1.0,1.01):
    c0,c1=np.linalg.solve([[-0.5,1.0],[-1.0,0.5]],[1.0,to])
    print(f" annulus tau_o/tau_i {to}: {solve('annulus',lambda y,a=c0,b=c1:-a*(1+y)/2+b/(1+y),2000,'C',0.5)['DU']:.6f}")
G_.close()
