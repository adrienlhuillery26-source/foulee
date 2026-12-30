import json,glob,collections,datetime as D,sys
from controle_plans import HARD
d=lambda s:D.date.fromisoformat(s)
X=[]
for g in sorted(glob.glob((sys.argv[1] if len(sys.argv)>1 else 'sortie')+'/ad/*.json')):
  y=json.load(open(g))
  y[0]['_h']=g[-6] in '23';X+=y
T=collections.defaultdict(lambda:collections.defaultdict(list));N=collections.Counter()
for x in X:
  o=x['o'];who=f"{o['nv']} {o['ob']}"+(' '+o['x'] if o.get('x') else '')
  ref=next(r for r in x['r'] if r['s']=='ref')
  for r in x['r']:
    if r['s']=='ref' and x.get('_h',0):continue
    s=r['s'];N[s]+=1;f=lambda k,v:T[s][k].append((who,v))
    if r.get('err'):f('ERR',r['err'][:150]);continue
    rec=r['rec'];ev=r['ev'];tr=o['ob'] in('tl','u80')
    if r['lost']:f('historique séances perdu',r['lost'])
    if r['snapOk'] is False:f('semaines passées modifiées','')
    if r.get('end')!='course' and s!='annul':f('course jamais atteinte',r.get('end') or 'non courue')
    if r.get('noplan'):f('plus de programme','')
    runs=[q for q in rec if q['t']!='course'];w=lambda a,b:sum(q['m']*(.75 if q.get('rl') else 1) for q in runs if a<=q['k']<b)
    longs=[(-1,max([1]+[x['p']['longest']*r['E']/60]))]
    allr=sorted(rec,key=lambda q:q['k'])
    first=max([1]+[q['m'] for q in allr if q['k']<15])
    for q in allr:
      if q['k']>=ev and q['t']!='course':
        p=[z['m']*(.75 if z.get('rl') else 1) for z in allr if 0<q['k']-z['k']<=30]
        m=q['m']*(.75 if q.get('rl') else 1);rf=max(p or [0])
        if q['t'] in('longue','tlong','footing','specific') and not r['rw'] and (rf<20 and m>45 or rf>=20 and m>max(rf*1.1,rf+(8 if o['nv']=='U' else 5))+1.5):f('sortie > +10 % (30 j)',f"J+{q['k']-ev} {q['t']} {m:.0f} min après {rf:.0f}")
    end=max(q['k'] for q in rec)
    pre=max(w(ev-7*i,ev-7*i+7) for i in range(1,4))
    # charge glissante sur 7 jours, contre le plus haut 7 j des 28 j d'avant
    for k in range(ev+7,end-6):
      a=w(k,k+7);b=max(max(w(j,j+7) for j in range(max(0,k-28),k-6)),pre*.6);
      if a>max(b*1.3,b+25):f('pic 7 j > +30 %',f"J+{k-ev} {a:.0f} min contre {b:.0f}");break
    H=[q for q in rec if q['t'] in HARD or q['t']=='course']
    for a,b in zip(H,H[1:]):
      if b['k']-a['k']<2 and b['k']>=ev:f('dures à moins de 48 h',f"J+{b['k']-ev} {a['t']}→{b['t']}");break
    # retour
    gap={'off7':7,'off14':14,'off14r':14,'off28':28,'c3':14,'c7':14}.get(s)
    if gap:
      a=w(ev+gap,ev+gap+7);lim={7:.95,14:.8,28:.65}[gap]
      if a>pre*lim:f('retour trop chargé',f"{a:.0f} min la 1re semaine contre {pre:.0f} avant ({a/pre*100:.0f} %)")
      if a<pre*.2 and end>=ev+gap+14:f('retour vide',f"{a:.0f} min contre {pre:.0f}")
      h=[q for q in H if q['t']!='course' and ev+gap<=q['k']<ev+gap+(3 if gap==7 or end-ev-gap<14 else 6)]
      if h:f('intensité trop tôt au retour',f"J+{h[0]['k']-ev-gap} {h[0]['n'] if 'n' in h[0] else h[0]['t']}")
    if s in('sick','c1','c6'):
      if w(ev,ev+5):f('course prévue pendant la maladie',w(ev,ev+5))
      h=[q for q in H if ev+5<=q['k']<ev+8]
      if h:f('intensité à moins de 3 j après maladie',f"J+{h[0]['k']-ev-5} {h[0].get('n')}")
      a=w(ev+5,ev+12)
      if s=='sick' and a>pre*.95:f('retour trop chargé',f"{a:.0f}/{pre:.0f}")
    if s in('pain4','pain6','c2','c6','c9'):
      h=[q for q in H if q['t']!='course' and ev+1<=q['k']<ev+7]
      if h:f('dure dans les 7 j après douleur',f"J+{h[0]['k']-ev} {h[0].get('n')}")
    if s=='dodo':
      a,b=w(ev,ev+7),sum(q['m'] for q in ref['rec'] if ev<=q['k']<ev+7)
      ha,hb=[sum(q.get('hx',0) for q in z if ev<=q['k']<ev+7) for z in(rec,ref['rec'])]
      if ha>=hb*.95 and hb and a>=b*.95:f('mauvais sommeil sans effet',f"{a}/{b} min, dures {ha:.0f}/{hb:.0f}")
    if s=='fat':
      a,b=w(ev+3,ev+14),sum(q['m'] for q in ref['rec'] if ev+3<=q['k']<ev+14)
      if a>=b*.92:f('fatigue peu allégée',f"{a:.0f}/{b}")
    if s=='vite' and r['vd']<=ref['vd']+.5:f('progrès non pris en compte',f"VDOT {r['vd']} / {ref['vd']}")
    if s=='lent' and r['vd']>=ref['vd']-.2:f('stagnation non prise en compte',f"VDOT {r['vd']} / {ref['vd']}")
    # le volume revient-il ? 2 à 6 semaines après un arrêt ou une maladie, sans douleur, au moins 60 % du volume d'avant sur une semaine (40 % après 4 semaines d'arrêt : la règle des +10 % sur la sortie longue ralentit le retour)
    fin={'off7':7,'off14':14,'off14r':14,'off28':28,'c3':14,'c7':14,'sick':5,'manq':20}.get(s)
    if fin and end>=ev+fin+42:
      b=max(w(j,j+7) for j in range(ev+fin+14,min(ev+fin+36,end-13)));lb=.4 if fin==28 else .6
      if b<pre*lb:f('volume qui ne revient pas',f"{b:.0f} min au mieux entre 2 et 6 semaines après, {pre:.0f} avant ({b/pre*100:.0f} %)")
    # affûtage
    if r.get('end')=='course' and s!='annul':
      pk=max(w(j,j+7) for j in range(max(ev if ev<end-13 else 0,end-70),end-6));l7=w(end-7,end)
      l7=w(end-6,end)
      # arrondi des séances à 5 min, et 80 min au moins permis (trois sorties courtes) ; arrêt terminé moins de 2 semaines avant la course : comparé au volume d'avant l'arrêt
      if gap and end-ev-gap<14:pk=max(pk,pre)
      if pk and l7>max(80,pk*.62+5):f('7 derniers jours > 62 % du pic',f"{l7:.0f}/{pk:.0f}")
      Lm=[q for q in runs if max(end-8,ev)<=q['k']<end and q['t'] in('longue','tlong') and q['m']>(125 if o['ob']=='u80' else 105)]
      if Lm:f('longue à J-7',Lm[0]['m'])
    # course ajoutée : affûtage et récupération
    if any(q.get('r')=='b1' for q in rec):
      kb=next(q['k'] for q in rec if q.get('r')=='b1');h=[q for q in H if kb<q['k']<kb+max(2,min(14,(next(q for q in rec if q.get('r')=='b1')['m']/6+(next(q for q in rec if q.get('r')=='b1').get('dp') or 0)/100)/4)) and q['t']!='course'] ;h2=[q for q in H if kb-2<=q['k']<kb]
      if h:f('dure trop tôt après la course ajoutée',f"J+{h[0]['k']-kb} après {next(q for q in rec if q.get('r')=='b1')['m']} min de course")
      if h2:f('dure à J-1/J-2 course ajoutée','')
    elif s in('ajout','c4','c8') and not(o.get('x')=='tard'):f('course ajoutée non rencontrée','')
    if s in('dist','tot','c2','c6','c7','c8','c9','c5','dplus','c3','tard','ajout'):
      r['al']=(r.get('cf') or [])[:3]
print(dict(N))
for s in T:
  print('##',s,'/',N[s])
  for k,v in sorted(T[s].items(),key=lambda a:-len({z[0] for z in a[1]})):
    u={z[0]:z for z in reversed(v)};print(f"   {k:42}{len(u):3}  ",' ; '.join(f"{a}: {b}" for a,b in list(u.values())[:3]))
if '-a' in sys.argv:
  for x in X:
    for r in x['r']:
      if r.get('cf') is not None:print(x['o']['nv'],x['o']['ob'],r['s'],r.get('pk'),r['cf'][:2],r['tips'])
