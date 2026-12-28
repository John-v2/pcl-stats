P=lambda s:[(x.rsplit(" ",4)[0],*[0 if v=="-" else int(v) for v in x.rsplit(" ",4)[1:]]) for x in s.split(";") if x]
for n,l in enumerate(open('data/boards.txt')):
  if not l.strip():continue
  d,a,b,x,y=l.strip().split('|')[:5];X,Y=P(x),P(y);k=lambda t,c:sum(p[c] for p in t)
  e=(k(X,1)-k(Y,2),k(Y,1)-k(X,2));srt=[t for t in(X,Y) if [p[4] for p in t]!=sorted((p[4] for p in t),reverse=True)]
  if max(map(abs,e))>2 or srt or len(X)!=len(Y):print(n+1,d,a,b,'W kills-L deaths',e[0],'L kills-W deaths',e[1],'sizes',len(X),len(Y),'order!' if srt else '')
print(n+1,'boards')
