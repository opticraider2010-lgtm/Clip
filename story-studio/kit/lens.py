import re,json
w=json.load(open('words.json')); W=w['shots'][0]['words']; n=lambda s:re.sub(r"[^a-z0-9']",'',s.lower()); c=0; T=[]
for q in re.findall(r'^N\("([^"]+)"',open('story.lua',encoding='utf-8').read(),re.M):
    k=q.split(); i=next(i for i in range(c,len(W)) if [n(x[2]) for x in W[i:i+len(k)]]==k); c=i+1; T.append((W[i][0],q))
T.append((w['total'],'END')); print(len(T)-1,'shots, total',w['total']); print([(q,round(a,1),round(b-a,1)) for (a,q),(b,_) in zip(T,T[1:]) if b-a>2.8 or b-a<.7])
