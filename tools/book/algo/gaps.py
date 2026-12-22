import subprocess,sys,glob,os
from PIL import Image
import numpy as np
pdf=sys.argv[1]; 
for f in glob.glob('/tmp/bk/g-*'): os.remove(f)
subprocess.run(['pdftoppm','-r','36','-gray','-png',pdf,'/tmp/bk/g']); out=[]
for f in sorted(glob.glob('/tmp/bk/g-*.png')):
    a=np.array(Image.open(f)); h=a.shape[0]; n=int(f[-7:-4]); body=a[int(h*.09):int(h*.915)]; rows=np.where((body<200).sum(1)>0)[0]
    if a.mean()<120 or not len(rows): continue
    g=1-(rows[-1]+1)/len(body)
    if g>.28: out.append((n,round(g*100)))

from pypdf import PdfReader
r=PdfReader(pdf); op={r.get_destination_page_number(v)+1 for k,v in r.named_destinations.items() if k.lstrip('/').startswith('c')}
print('장 끝이 아닌 빈 쪽:',[(n,g) for n,g in out if n+1 not in op and n!=len(r.pages)-1])
