from data import *
ref=lm('5200'); Sr=at(ref,'S',YD)
flows={'ch5186':ref,'ch1000':lm('1000'),'ch182':lm180(),'ch109':kas('109'),'ch150':kas('150'),
 'EK180':pek('180'),'EK360':pek('360'),'EK550':pek('550'),'EK1000':pek('1000'),'PZ180':ppz(),
 'pl670':plate('0670'),'pl1000':plate('1000'),'pl4000':sill()}
for n,d in flows.items():
    y=d['y']
    if n.startswith('pl'):
        m=(y<=40)
        t=d['tau']; print(n,'Re_tau',d['Re'],'total stress range y<=40: %.4f..%.4f'%(t[m].min(),t[m].max()),'at 53: %.4f'%at(d,'tau',53.),'wall S %.5f'%d['S'][0],'edge tau %.4f'%t[-1])
    elif n=='ch182': print(n,'no stress column; uv from momentum; wall S %.5f'%d['S'][0], 'min uv %.1e'%d['uv'].min())
    else:
        r=d['S']+d['uv']-d['tau']; print(n,'balance max|res| all %.4f, y<=40 %.4f; npts<40 %d'%(np.abs(r).max(),np.abs(r[y<=40]).max(),(y<=40).sum()))
print('\nData Delta (mean ln S/S5186, y+ 10-40):')
for n,d in flows.items():
    if n=='ch5186': continue
    x=np.log(at(d,'S',YD)/Sr); print('%-7s %+.4f'%(n,x.mean()))
print('\nR core line: range of ln(l/l5186) over y+ 5-40 (data only)')
yy=np.linspace(5,40,141); l0=lmix(ref,yy)
for n in ['EK180','PZ180','ch182','ch109','ch150']:
    x=np.log(lmix(flows[n],yy)/l0); print('%-6s mean %+.3f min %+.3f max %+.3f range %.3f   at 5,10,20,30,40:'%(n,x.mean(),x.min(),x.max(),np.ptp(x)),
      np.round([x[np.argmin(abs(yy-v))] for v in (5,10,20,30,40)],3) if n not in('ch109','ch150') else '(ratios) '+str(np.round([x[np.argmin(abs(yy-v))] for v in (5,10,20,30,40)],3)))
print('\nL6 data: ln[max(l/y, 60-100)/(l/y at 200)]')
for n in ['ch1000','pl4000','ch5186']:
    d=flows[n]
    for N in (401,801):
        yy=np.linspace(60,100,N); m=(lmix(d,yy)/yy); print(n,N,'%.4f'%np.log(m.max()/(lmix(d,200.)/200)),'argmax %.0f'%yy[m.argmax()])
