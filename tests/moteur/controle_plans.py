# Contrôles d'un plan : check(x) rend la liste (critère, semaine, valeur fautive). Un seul cas en échec = critère en échec.
import json,glob,sys,datetime as D,collections
d=lambda s:D.date.fromisoformat(s)
RW=[(8,1),(8,1.5),(6,2),(5,3),(4,5),(3,8),(2,12),(1,20),(1,25),(1,30)]
HARD={'seuil','subT','vo2','short','fartlek','specific','hills','climb','descent'}
def med(a):a=sorted(a);return a[len(a)//2]
def check(x):
    o,r,p=x['o'],x['r'],x['p'];F=[]
    f=lambda k,w,v:F.append((k,w,v))
    if r.get('err'):f('ERR',None,r['err']);return F
    # avant 20 ans, la FFA limite la distance : pas de programme au-delà (15 km à 16 et 17 ans, 25 km à 18 et 19 ans)
    dkm={'k5':5,'k10':10,'semi':21.1,'mar':42.2,'tc':21,'tl':42,'u80':80,'u100':100,'u160':165}.get(o['ob'],0);mxk=15 if o.get('age',34)<18 else 25 if o.get('age',34)<20 else 1e9
    if r.get('noplan') and dkm>mxk:return F
    if r.get('noplan'):f('NOPLAN',None,'aucun programme');return F
    if dkm>mxk:f('AGE_DISTANCE',None,f'{dkm} km proposés à {o['age']} ans' )
    W=r['W'];lvl=r['lvl'];rw=r['rw'];age=o.get('age',34);inj=o.get('inj');tr=o['ob'] in('tc','tl','u80','u100','u160');rc=o['ob']!='base';nd=o['nd']
    ultra=o['ob'] in('u80','u100','u160');fin=[w for w in W if any(s['t']=='course' for s in w['S'])]
    rd=x['rd'] if rc else None
    tot=[round(sum(s['m']*(.75 if s.get('rl') else 1) for s in w['S'] if s['t']!='course')) for w in W];hasc=[any(s['t']=='course' for s in w['S']) for w in W]
    load=[i for i,w in enumerate(W) if w['k']=='load' and w['ph']!='affut' and not hasc[i]]
    # P1 plus longue sortie : +10 % (5 min d'arrondi) sur la plus longue des 30 jours d'avant
    runs=[];base=max(p['lgm'],(p['lg'] or 0)*r['E']/60)
    t0=d(W[0]['st']);runs.append((t0-D.timedelta(1),base))
    allS=sorted([(d(s['d']),s,w['i']) for w in W for s in w['S']],key=lambda a:a[0])
    if not rw:
        for dt,s,i in allS:
            if s['t']=='course':runs.append((dt,s['m']));continue
            ref=max([m for q,m in runs if 0<(dt-q).days<=30] or [0]);m=s['m']*(.75 if s.get('rl') else 1)
            if ref>=20 and m>max(ref*1.10,ref+5)+1.5 and s['t']!='hike':f('P1_sortie+10%',i+1,f"{s['t']} {round(m)} min après {round(ref)} max sur 30 j (+{round((m/ref-1)*100)} %)")
            runs.append((dt,m))
    # P2 volume : hausse d'une semaine de charge sur le max des 3 semaines d'avant, 15 % (ou 15 min) ; pic > 30 % sur 2 semaines
    for i in load:
        if i<1:continue
        if any(hasc[max(0,i-3):i]):continue
        ref=max(tot[max(0,i-3):i])
        if ref and tot[i]>max(ref*1.15,ref+15)+2:f('P2_hausse_semaine',i+1,f"{tot[i]} min après {ref} max (+{round((tot[i]/ref-1)*100)} %)")
    # P3 départ
    hab=p['hab']
    if len(W)>1 and hab>=60 and tot[0]>max(hab*1.15,hab+20):f('P3_depart',1,f"{tot[0]} min pour {round(hab)} d'habitude")
    # P4 semaines allégées : 4 semaines de charge de suite au plus (3 si 50 ans+/blessure) et baisse de 20 %
    mx=3 if (age>=50 or inj) else 4;c=0;pk=0
    for i,w in enumerate(W):
        if w['k']=='load' and w['ph']!='affut' and not hasc[i]:
            c+=1;pk=max(pk,tot[i])
            if c==mx+1 :f('P4_sans_allegee',i+1,f"{c} semaines de charge de suite")
        else:
            if w['k']=='recup' and pk and tot[i]>pk*.82 and w['ph']!='affut':f('P4_allegee_faible',i+1,f"{tot[i]} min pour {pk} avant (-{round((1-tot[i]/pk)*100)} %)")
            c=0;pk=0
    # P5 stagnation : plus de 6 semaines de charge sans hausse d'aucun levier (volume, longue, D+, minutes soutenues).
    # Un palier est normal quand le temps disponible est rempli ou que le volume utile est atteint ; c'est un échec si l'appli n'en dit pas la raison et le moyen d'aller plus haut.
    best=[0,0,0,0];st=0
    if o.get('prog',2)!=0 and not o.get('injNow'):
        for i in load:
            S=W[i]['S'];v=[tot[i],max([s['m'] for s in S if s['t'] in('longue','tlong')] or [0]),W[i]['dpT'] if tr else 0,sum(s.get('hx',0) for s in S)]
            up=any(a>b*1.02 and a>b+1 for a,b in zip(v,best));best=[max(a,b) for a,b in zip(v,best)]
            st=0 if up else st+1
            if st==7 and not('C\'est voulu : ' in r.get('plat','') and 'Pour monter plus haut : ' in r.get('plat','')):f('P5_stagnation',i+1,f"palier non expliqué, 7 semaines de charge sans hausse (volume {v[0]}, longue {v[1]}, D+ {v[2]}, soutenu {round(v[3])} min)");
    # I1 intensité : 25 % du temps au plus au-dessus de l'endurance (semaine chargée), 20 % en moyenne du programme
    hxs=0;tt=0
    for i in load:
        h=sum(s.get('hx',0) for s in W[i]['S']);hxs+=h;tt+=tot[i]
        if tot[i] and h/tot[i]>.25 and h>12:f('I1_intensite_sem',i+1,f"{round(h)} min sur {tot[i]} ({round(h/tot[i]*100)} %)")
    if tt and hxs/tt>.21:f('I1_intensite_moy',None,f"{round(hxs/tt*100)} % du temps")
    # I2 séances dures : 48 h, nombre
    H=[(dt,s,i) for dt,s,i in allS if s['t']=='course' or s['t'] in HARD]
    for a,b in zip(H,H[1:]):
        if (b[0]-a[0]).days<2:f('I2_48h',b[2]+1,f"{a[1]['t']} puis {b[1]['t']} à {(b[0]-a[0]).days} j")
    for i,w in enumerate(W):
        n=sum(s['t'] in HARD for s in w['S']);m=1 if (age>=60 or nd<=3) else 2
        if n>m:f('I2_nombre',i+1,f"{n} séances dures (max {m})")
    # L1 part de la longue
    cap={2:.72,3:.6}.get(nd,.5 if tr or o['ob']=='mar' else .47)
    if not rw:
        for i in load:
            L=max([s['m'] for s in W[i]['S'] if s['t'] in('longue','tlong')] or [0])
            if tot[i] and i>0 and L/tot[i]>cap+.03 and not any(s.get('rl') for s in W[i]['S']):f('L1_part_longue',i+1,f"{L} min sur {tot[i]} ({round(L/tot[i]*100)} %, max {round(cap*100)})")
    al=' '.join(r['conf'])+' '+r['feas'];alert=bool(r['feas']) or 'ultra' in r['tips'] or 'trop courte' in al or 'course-marche' in al
    if rc and fin:
        iF=[w['i'] for w in W if any(s['t']=='course' and s['r']=='r1' for s in w['S'])]
        iF=iF[0] if iF else len(W)-1;RD=d(rd);race=[s for s in W[iF]['S'] if s['t']=='course' and s['r']=='r1'];T=race[0]['m'] if race else 0
        pre=[(dt,s,i) for dt,s,i in allS if dt<RD]
        Lm=max([s['m'] for dt,s,i in pre if s['t'] in('longue','tlong')] or [0]);kmm=max([s['km'] for dt,s,i in pre if s['t'] in('longue','tlong')] or [0])
        need={'k5':0,'k10':45 if lvl==0 else 60,'semi':90 if lvl else 85,'mar':140,'tc':min(150,T*.65),'tl':min(210,T*.5),'u80':240,'u100':270,'u160':300}[o['ob']]
        x['Lm']=Lm;x['T']=T
        if max(Lm,p.get('lgm',0))<need*.9 and not alert:f('L2_longue_insuffisante',None,f"{Lm} min au plus, {round(need)} utiles, sans alerte")
        x['spec']=0
        if o['ob'] in('mar','semi') and Lm>(165 if o['ob']=='mar' else 150)+5 :f('L3_longue_excessive',None,f"{Lm} min")
        # objectif irréaliste : l'app prévient-elle ?
        wk=(RD-t0).days/7
        unreal=(o['nv']=='U' and o['ob'] in('semi','mar','tc','tl','u80','u100','u160') and wk<40) or (o['nv']=='D' and ((o['ob'] in('mar','tl') and wk<20) or ultra)) or (o['nv']=='I' and o['ob'] in('u100','u160') and wk<40) or (o['dl']==0 and (o['nv'] in 'UD' and o['ob']!='k5' or o['nv']=='I' and o['ob'] in('mar','tl','u80','u100','u160')))
        if unreal:
            if not alert:f('R1_irrealiste_sans_alerte',None,f"{round(wk)} semaines, sortie longue max {Lm} min, {round(T/60,1)} h de course prévues")
            if not r['conf'] and 'ultra' not in r['tips']:f('R2_alerte_questionnaire_seul',None,'alerte seulement dans le questionnaire, rien dans le programme')
        # A affûtage
        n0=iF
        if n0>=5 and load:
            pk=max(tot[max(0,n0-8):n0] or [0]);wkL=tot[iF]
            d7=sum(s['m'] for dt,s,i in pre if (RD-dt).days<=6);d14=sum(s['m'] for dt,s,i in pre if (RD-dt).days<=13)
            if pk and not rw:
                if d7>pk*.62:f('A1_7j_trop_charges',iF+1,f"{d7} min les 7 derniers jours pour un pic de {pk} (-{round((1-d7/pk)*100)} %)")
                if d7<pk*.15 and pk>150:f('A1_7j_trop_vides',iF+1,f"{d7} min pour {pk}")
                if o['ob'] in('mar','tl','u80','u100','u160') and d14/2>pk*.65:f('A2_2sem_trop_chargees',iF,f"{d14//2} min par semaine sur les 2 dernières pour un pic de {pk} (-{round((1-d14/2/pk)*100)} %)")
                if not any(s['t'] in HARD for dt,s,i in pre if 2<=(RD-dt).days<=10) and not o.get('injNow') and lvl>0:f('A3_sans_rappel',iF+1,'aucune intensité de J-10 à J-2')
                if any(s['t'] in HARD for dt,s,i in pre if (RD-dt).days<=2):f('A4_dur_J-2',iF+1,'séance dure à J-1 ou J-2')
                l7=max([s['m'] for dt,s,i in pre if (RD-dt).days<=8 and s['t'] in('longue','tlong')] or [0])
                lim=120 if ultra else 100
                if l7>lim+5:f('A5_longue_J7',iF,f"sortie longue de {l7} min à 7 jours de la course")
            # pic : la semaine la plus haute tombe entre 2 et 6 semaines avant
            # après un premier objectif A, la préparation repart : on regarde le pic de la partie qui mène à la course
            a0=max([i+1 for i in range(n0) if any(s['t']=='course' and any(e['id']==s.get('r') and e.get('prio')=='A' for e in o.get('races',[])) for s in W[i]['S'])] or [0])
            hi=max(range(a0,n0),key=lambda i:tot[i]) if n0>a0 else 0
            if n0-a0>6 and n0-max(i for i in range(a0,n0) if tot[i]>=.93*tot[hi])>6 :f('C2_pic_trop_tot',hi+1,f"dernier volume haut {n0-max(i for i in range(a0,n0) if tot[i]>=.93*tot[hi])} semaines avant")
        # C1 phases
        ph=[w['ph'] for w in W[:iF+1]]
        if len(ph)>=10 and not rw:
            for q in('base','spec','affut'):
                if q not in ph:f('C1_phase_absente',None,q)
        # S spécificité
        last=[(dt,s,i) for dt,s,i in pre if (RD-dt).days<=63]
        if n0>=9 and not rw and not o.get('injNow') and lvl>0:
            ns=sum(1 for dt,s,i in last if s['t']=='specific' or 'allure' in (s.get('n')or'') and 'régulière' not in s['n'])
            if not tr and ns<4:f('S1_specifique',None,f"{ns} séances à allure de course sur 9 semaines")
            if tr:
                mx=max(w['dpT'] for w in W[:iF]);dp=race[0]['dp'] if race else 0
                x['dpm']=mx
                if dp>=300 and mx<dp*(.4 if ultra else .5) and 'dplus' not in r['tips']:f('T1_Dplus',None,f"{mx} m par semaine au plus pour {dp} m de course, sans le dire")
                if o['re']!='plat':
                    nD=sum(1 for dt,s,i in last if s['t']=='descent' or 'descent' in (s.get('n')or'').lower());nC=sum(1 for dt,s,i in last if s['t'] in('climb','hills','hike') or 'mont' in (s.get('n')or'').lower())
                    if nD<(1 if inj and len(W)<=12 else 2):f('T2_descente',None,f"{nD} séances avec descente sur 9 semaines")
                    if nC<3:f('T3_montee',None,f"{nC} séances de montée")
                    if ultra or o['re']=='mont':
                        nH=sum(1 for dt,s,i in last if s['t']=='hike' or 'marche' in (s.get('n')or''))
                        if nH<2:f('T4_marche',None,f"{nH} séances avec marche rapide sur 9 semaines")
                if not ultra and False:pass
            if tr and ultra:
                txt=' '.join((s.get('nt')or'')+(s.get('note')or'') for dt,s,i in last).lower()
                if 'glucides' not in txt and not('Sortie longue trop courte' in al):f('T5_nutrition',None,'aucun repère de glucides')
                if 'sac' not in txt and 'matériel' not in txt:f('T6_materiel',None,'aucun')
                if T>=13*60 and not any(k in txt for k in('frontale','nuit')):f('T7_nuit',None,f"course de {round(T/60)} h, aucune sortie ni conseil de nuit")
                if not any(s.get('rl') for dt,s,i in pre) and not any(s.get('ch') for dt,s,i in pre) and lvl>=2 and Lm<T*.25 and not('Sortie longue trop courte' in al):f('T8_enchainement',None,f"ni rando-course longue ni week-end choc, plus longue sortie {Lm} min pour {round(T/60)} h")
        if tr:
            q=p.get('dplus') or None
            for i,w in enumerate(W[:iF]):
                if w['k']=='load' and w['ph']!='affut':
                    if q and w['dpT']>max(q*1.12,q+75):f('T9_hausse_Dplus',i+1,f"{w['dpT']} m après {q}")
                    q=max(q or 0,w['dpT'])
    # V variété
    if not rw:
        K=[(i,s['t'],s['n'].split(', récup')[0]) for w in W for i in[w['i']] for s in w['S'] if s['t'] in HARD]
        for i in range(len(W)):
            a=[k[2] for k in K if k[0]==i];ty=[k[1] for k in K if k[0]==i]
            if len(set(a))<len(a):f('V1_double_semaine',i+1,f"deux fois « {[z for z in a if a.count(z)>1][0]} »")
            elif len(ty)>1 and len(set(ty))<len(ty):f('V1b_meme_type_semaine',i+1,ty[0]+' deux fois')
            if len(set(k[2] for k in K if k[0] in(i,i-1)))<len([1 for k in K if k[0] in(i,i-1)]) and i>0 and set(a)&set(k[2] for k in K if k[0]==i-1):f('V2_identique_suite',i+1,f"« {sorted(set(a)&set(k[2] for k in K if k[0]==i-1))[0]} » deux semaines de suite")
        c=collections.Counter(k[2] for k in K)
        if len(W)>=12 and c:
            t,n=c.most_common(1)[0]
            if n>max(4,len(K)*.2):f('V3_seance_dominante',None,f"« {t} » {n} fois sur {len(K)}")
        # qualités travaillées
        if len(W)>=12 and lvl>0 and not inj and not o.get('injNow') and o.get('prog',2)>0 and age<60:
            ty=set(k[1] for k in K);st=any('lignes droites' in (s.get('n')or'') for w in W for s in w['S'])
            for nm,ok in(('seuil',ty&{'seuil','subT'}),('VMA',ty&{'vo2','short','fartlek'}),('côtes',ty&{'hills','climb'} or o['re']=='plat'),('vitesse',st or ty&{'short'} or 'vitesse' in[s['t'] for w in W for s in w['S']])):
                if not ok:f('C3_qualite_absente',None,nm)
    # F renfo
    for i in load:
        if sum(1 for q in W[i]['str'] if q[1]=='force')<1:f('F1_sans_renfo',i+1,'aucun renfo');break
    if tr and rc and lvl>0 and not inj and not o.get('injNow') and not any(q[2]=='trail' for w in W for q in w['str']) and len(W)>8:f('F2_excentrique',None,'aucun renfo excentrique')
    # M durée minimale
    for dt,s,i in allS:
        if s['t'] not in('course',) and 'ctivation' not in (s.get('note')or'') and s['m']<((12 if o.get('injNow') else 15) if rw else 20) and i>0:f('M1_trop_court',i+1,f"{s['t']} de {s['m']} min");break
    # B blessure récente : rien de rapide avant 6 semaines
    if inj:
        for dt,s,i in allS:
            if i<6 and s['t'] in('vo2','short','hills','descent','vitesse') :f('B1_vitesse_blessure',i+1,s['t']);break
    if o.get('injNow'):
        for dt,s,i in allS:
            if s['t'] in HARD:f('B2_dur_douleur',i+1,s['t']);break
    # N volume max soutenable selon niveau
    vm=max(tot);lim={0:330,1:420,2:600,3:900}[lvl]
    if vm>lim:f('N1_volume_niveau',tot.index(vm)+1,f"{vm} min pour le niveau {lvl} (max {lim})")
    return F
