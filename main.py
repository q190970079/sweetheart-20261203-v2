import os,json,re
W=lambda z:re.findall(r'\w+',z)
B=lambda z:{x.lower() for x in z if x[2:]}
A=lambda z:{x for x in z if x!=x.lower() and x!='I'}
for i in os.listdir('/input'):
 n,o,h,g=json.load(open('/input/'+i,'rb')).values()
 S=B(W(g));p='';q=set()
 for y in h:
  if y<'t':p=y[11:]
  elif S&B(z:=W(y[6:])):q|=A(z)
 x='x rant yay x x x sorry x x rest safe hype x friend quest'.split()[sum(o.encode())%17];r=' '.join(sorted(q)+[n,x])
 if W(r.lower())==W(p.lower()):r+=' '+x
 open('/output/'+i[:-2]+'out','w').write(json.dumps({'remember':re.findall(r'\S.{,99}(?= |$)', ' '.join(sorted(A(W(g))))),'reply':r}))
