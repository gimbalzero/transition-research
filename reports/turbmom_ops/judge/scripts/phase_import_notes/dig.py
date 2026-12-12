import numpy as np, sys
from PIL import Image
a=np.array(Image.open(sys.argv[1]).convert('L'))<128
# region of figure roughly top third
sub=a[200:1200, 700:2000]
rows=np.where(sub.sum(1)>600)[0]+200; cols=np.where(sub.sum(0)>500)[0]+700
print('rows',rows); print('cols',cols)
