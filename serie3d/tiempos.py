# Uso: python3 tiempos.py capNN -> meta.json. Lee lines.json y ajustes.json {cola:{plano:seg}, clave:{palabra:color}, rotulo:{plano,desde,texto,tam}}
import json,re,sys
K=sys.argv[1]; L=json.load(open(K+'/lines.json')); J=json.load(open(K+'/ajustes.json')); S=[];C=[];V=[];T=0
for i,ph in enumerate(L):
  t0=T;t=T+.05;P=[]
  for j,(p,d) in enumerate(ph):
    P.append(t-t0);V.append([f'a/{i:02d}_{j}.wav',t]);w=p.split();n=[len(re.sub(r'\W','',q))+1.6+(2.2 if q[-1] in ',.:?' else 0) for q in w];n[-1]-=2.2*(w[-1][-1] in ',.:?');s=t
    for q,m in zip(w,n): e=s+d*m/sum(n);C.append([s,e,q.strip(',.:;'),J['clave'].get(re.sub(r'\W','',q.lower())),q]);s=e
    t+=d+.18
  T=round((t+J['cola'].get(str(i),.38))*30)/30;S.append(dict(t0=t0,d=T-t0,P=P+[1e9]))
json.dump(dict(S=S,C=C,V=V,T=T,rotulo=J.get('rotulo'),rotulo0=J.get('rotulo0'),entrada=J.get('entrada',.4)),open(K+'/meta.json','w'),ensure_ascii=False);print('total',round(T,1),'s');[print(i,'inicio',round(q['t0'],2),'dura',round(q['d'],2),'frases',[round(x,2) for x in q['P'][:-1]]) for i,q in enumerate(S)]
