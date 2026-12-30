// Étape 5 : suit le programme jour par jour, applique un imprévu, puis suit ce que l'app conseille jusqu'à la course
const S0=require('./sim.js');const{ouvrir,page,L,prof,ad,mk,inPage,fs,SORTIE}=S0;
const OBS=['k10','semi','mar','tl','u80'],NVS={D:3,I:4,C:5,X:6};
const CAS=[];for(const nv in NVS)for(const ob of OBS)if(!(nv==='D'&&ob==='u80'))CAS.push({nv,ob,re:ob==='tl'||ob==='u80'?'val':'plat',nd:NVS[nv],wk:S0.WK[ob][1],dl:1});
// chaque scénario : liste d'effets ; j = jour depuis l'événement
// coureurs croisés : âge, blessure passée, autre course inscrite, imprévu tardif (evp = part de la préparation déjà faite)
CAS.push({nv:'I',ob:'semi',re:'plat',nd:4,wk:14,dl:1,age:65,x:'age'},{nv:'C',ob:'mar',re:'plat',nd:5,wk:18,dl:1,age:58,x:'age'},{nv:'D',ob:'k10',re:'plat',nd:3,wk:12,dl:1,inj:1,x:'bless'},{nv:'C',ob:'u80',re:'val',nd:5,wk:24,dl:1,inj:1,x:'bless'},{nv:'I',ob:'mar',re:'plat',nd:4,wk:18,dl:1,races:[{id:'b2',prio:'B',dist:21.1,w:13}],x:'abc'},{nv:'I',ob:'semi',re:'plat',nd:4,wk:14,dl:1,evp:.75,x:'tard'},{nv:'C',ob:'tl',re:'val',nd:5,wk:18,dl:1,evp:.75,x:'tard'},{nv:'D',ob:'mar',re:'plat',nd:3,wk:18,dl:1,evp:.7,age:52,inj:1,x:'tard'});
// ultra débutants en course-marche
for(const ob of['k5','k10','semi'])CAS.push({nv:'U',ob,re:'plat',nd:3,wk:S0.WK[ob][1],dl:1,x:'ultra débutant'});
const SC={ref:[],manq:[{sk:[0,20],p:.4}],off7:[{sk:[0,6],p:1}],off14:[{sk:[0,13],p:1}],off14r:[{sk:[0,13],p:1,reb:14}],off28:[{sk:[0,27],p:1}],sick:[{sick:[0,4]}],pain4:[{pain:4}],pain6:[{pain:6}],dodo:[{well:[0,6],w:{sl:1,lg:3,en:2,st:4,slh:5}}],fat:[{rpe:[0,13],d:2},{chk:2,fat:5}],vite:[{rpe:[0,55],d:-2},{chrono:14,x:1.05}],lent:[{rpe:[0,55],d:2}],jmoins:[{jours:-2}],jplus:[{jours:1}],dist:[{dist:1}],tot:[{date:-21}],tard:[{date:28}],dplus:[{dp:2}],ajout:[{race:28}],annul:[{del:1}],
 c1:[{sick:[0,4]},{sk:[5,11],p:.5}],c2:[{pain:4},{date:-14}],c3:[{sk:[0,13],p:1},{dp:1.6}],c4:[{jours:-1},{race:21},{well:[0,6],w:{sl:1,lg:3,en:2,st:4,slh:5}}],c5:[{sk:[0,9],p:1},{dist:1},{rpe:[10,40],d:2}],c6:[{sick:[0,4]},{pain:4},{dist:1}],c7:[{sk:[0,13],p:1},{jours:-1},{date:-14}],c8:[{rpe:[0,13],d:2},{chk:2,fat:5},{race:21},{dp:2}],c9:[{pain:6},{sk:[7,20],p:.6},{date:14}],c10:[{well:[0,6],w:{sl:1,lg:3,en:2,st:4,slh:5}},{jours:1},{rpe:[7,28],d:2}]};
module.exports={CAS,SC};
const run=async([st,o,sc,seed])=>{const X=window.__X,F=window.__F,ad=(d,n)=>X('addD')(d,n);
 const T0=st.T0,N=o.wk*7,ev=Math.round(N*(o.evp||.42)/7)*7+1;
 const day=(k,E,rnd,rec,m)=>{const d=ad(T0,k);window.__TODAY=d;F.state.time=null;F.state.sel='auto';F.state.ready=null;F.state.adj=0;const j=k-ev;
  let W=null;for(const e of E){if(e.sick&&j>=e.sick[0]&&j<=e.sick[1])W={...(W||{}),sick:1};if(e.well&&j>=e.well[0]&&j<=e.well[1])W={...(W||{}),...e.w}}
  if(m.pain>0&&W==null&&m.pd!=null&&k<=m.pd+(m.pain>=6?6:2))W={pain:m.pain>=6?2:1};if(W){window.__w={date:d,...W};X('state.well=[...state.well.filter(w=>w.date!==__w.date),cleanWell(__w)]')}
  X('M=model()');X('freezePlan()');
  const P=F.M.plan;if(!P||P.cur<0)return'fin';const rr=F.state.races.find(r=>r.date===d);if(rr){rec.push({k,d,t:'course',m:Math.round(X('predictRace')(rr)/60),r:rr.id,dp:rr.dplus});if(rr.id==='r1')return'course';return}
  X('renderJour()');const res=X('resolveToday(M,effReady())'),q=X('TY')[res.t];if(['repos','done','libre','force','race'].includes(res.t)||!q||q.norun){return}
  const S=X('S');if(!S)return;let skip=0,dr=0;for(const e of E){if(e.sk&&j>=e.sk[0]&&j<=e.sk[1]&&rnd()<e.p)skip=1;if(e.rpe&&j>=e.rpe[0]&&j<=e.rpe[1])dr=e.d}if(skip)return;
  let hx=0;for(const g of S.segs||[])if(X('WZS').has(g.z))hx+=X('segDur')(g,F.M)/60;const dur=Math.round(S.dur/60);let pn=0;const pe=E.find(e=>e.pain);if(pe&&j>=0&&m.pd==null){pn=pe.pain;m.pain=pn;m.pd=k}
  window.__l={id:'s'+k,date:d,type:res.t,dur,dist:+(S.km||dur/6).toFixed(1),dplus:S.dp||0,rpe:Math.max(1,Math.min(10,(S.rpe||4)+dr)),pain:pn,done:dr>1&&(S.rpe||4)>=6&&rnd()<.4?'non':'oui',rung:S.rung,ts:1};X('state.logs.push(cleanLog(__l))');rec.push({k,d,t:res.t,m:dur,hx:+hx.toFixed(1),dp:S.dp||0,n:S.title,rl:S.rl||res.o?.rl?1:0,km:__l.dist})};
 const mkr=s=>()=>(s=(s*1103515245+12345)%2147483648)/2147483648;
 const load=q=>{window.__st=JSON.parse(JSON.stringify(q));X('state.p=__st.p;state.logs=__st.logs.map(cleanLog);state.races=__st.races.map(cleanRace);state.plan=__st.plan;state.sports=[];state.well=__st.well||[];0')};
 window.__TODAY=T0;load(st);const pre=[],mm={};const r0=mkr(seed);for(let k=0;k<ev;k++)day(k,[],r0,pre,mm);
 const snap=JSON.stringify({p:F.state.p,logs:F.state.logs,races:F.state.races,plan:F.state.plan,well:F.state.well});const out=[];
 for(const s of sc){const E=st.SC[s],t=performance.now();const o1={s,ev,note:[]};try{load(JSON.parse(snap));const rec=pre.map(x=>({...x})),m={},rnd=mkr(seed+7);window.__TODAY=ad(T0,ev);const nl=F.state.logs.length,sn0=JSON.stringify(Object.fromEntries(Object.entries(F.state.plan.snap||{}).filter(([a])=>a<ad(T0,ev-7))));
  const R=()=>F.state.races.find(r=>r.id==='r1');const vol0=X('M=model(),M.plan.vol.peak');
  for(const e of E){if(e.jours){const p=F.state.p,n=Math.max(2,Math.min(7,p.spw+e.jours));p.spw=n;p.days=st.DAYS[n]}
   if(e.dist){const r=R();r.dist=r.kind==='trail'?Math.round(r.dist*1.6):r.dist<11?21.0975:r.dist<22?42.195:21.0975;if(r.kind==='trail')r.dplus=Math.round(r.dplus*1.6)}
   if(e.date)R().date=ad(R().date,e.date);if(e.dp){const r=R();r.dplus=r.dplus?r.dplus*e.dp:300}
   if(e.race){window.__r={id:'b1',name:'Ajout',date:ad(R().date,-e.race),prio:'B',status:'inscrit',kind:R().kind,dist:Math.min(21.0975,R().dist/2),dplus:Math.round((R().dplus||0)/2),target:null};X('state.races.push(cleanRace(__r))')}
   if(e.del){F.state.races=F.state.races.filter(r=>r.id!=='r1')}}
  if(E.some(e=>e.dist||e.date||e.dp||e.race||e.del||e.jours)){X('M=model()');o1.cf=(F.M.plan?.conf||[]).map(c=>c.t);o1.tips=F.M.plan?X('planTips(M,M.plan,state.plan)').map(t=>t.k):null;o1.noplan=!F.M.plan||undefined;o1.pk=[Math.round(vol0),F.M.plan&&Math.round(F.M.plan.vol.peak)]}
  let end='';for(let k=ev;k<N+60;k++){for(const e of E){if(e.reb&&k===ev+e.reb){window.__TODAY=ad(T0,k);X('M=model()');o1.mi=X('missInfo()');const c=X('missCfg()');if(c){const old=F.state.plan;F.state.plan=c;o1.reb=k}}
    if(e.chk!=null&&k===ev+e.chk)F.state.p.checks=[...(F.state.p.checks||[]),{date:ad(T0,k),fat:e.fat,motiv:3,pain:0,dispo:'pareil'}];
    if(e.chrono&&k===ev+e.chrono){window.__v=F.M.vd*e.x;window.__TODAY=ad(T0,k);window.__r={id:'c5',name:'Chrono',date:ad(T0,k-1),prio:'C',status:'fait',kind:'route',dist:5,dplus:0,result:Math.round(X('raceT(__v,5000)')*60)};X('state.races.push(cleanRace(__r))')}}
   end=day(k,E,rnd,rec,m);if(end)break;if(s==='off14'&&k===ev+14)o1.mi=X('missInfo()')}
  o1.end=end;o1.rec=rec;o1.lost=nl-F.state.logs.filter(l=>l.date<ad(T0,ev)).length;const sn1=F.state.plan.snap||{};o1.snapOk=o1.reb?null:Object.entries(JSON.parse(sn0)).every(([a,b])=>JSON.stringify(sn1[a])===JSON.stringify(b));o1.vd=+F.M.vd.toFixed(2);o1.W=F.M.plan?.weeks.map(w=>({st:w.start,ph:w.phase,k:w.kind}));o1.lvl=F.M.level;o1.rw=!!F.M.runwalk;o1.E=Math.round(F.M.Z.E)}catch(e){o1.err=e.message+' '+(e.stack||'').slice(0,300)}o1.ms=Math.round(performance.now()-t);out.push(o1)}
 return out};
// QUI="C mar,X k10" : seulement ces coureurs ; IMP=off14,c9 : seulement ces imprévus
// node adaptation.js [part] [nombre de parts] [court] : tous les coureurs × tous les imprévus (court : 4 coureurs)
if(require.main===module)(async()=>{const[part,np]=[+process.argv[2]||0,+process.argv[3]||1],J=CAS.filter((_,i)=>process.argv[4]!=='court'||i%5===2).filter(o=>!process.env.QUI||process.env.QUI.split(',').includes(o.nv+' '+o.ob+(o.x?' '+o.x:''))).flatMap(o=>[1,2,3].map(h=>[o,h])).filter((_,i)=>i%np===part),nav=await ouvrir();fs.mkdirSync(SORTIE+'/ad',{recursive:true});
 for(const[o,h]of J){const sc=['ref',...Object.keys(SC).filter(k=>k!=='ref').filter((_,i)=>i%3===h-1).filter(k=>!process.env.IMP||process.env.IMP.split(',').includes(k))],pg=await page(nav,{local:L({p:prof()}),hash:'jour'});await pg.evaluate(inPage);await pg.addScriptTag({content:'window.__run='+run.toString()});const c=mk(o),st={...c.st,T0:ad(0),SC,DAYS:S0.DAYS},r=await pg.evaluate(a=>window.__run(a),[st,o,sc,o.nv.charCodeAt(0)*97+o.ob.length*31]);fs.writeFileSync(`${SORTIE}/ad/${o.nv}_${o.ob}${o.x?'-'+o.x:''}_${h}.json`,JSON.stringify([{o,rd:c.rd,p:{...c.st.p,recs:0},r}]));console.log(o.nv,o.ob,h,r.filter(x=>x.err).map(x=>x.s+':'+x.err)[0]||'',pg.errs[0]||'');await pg.context().close()}
 await nav.fermer()})();
