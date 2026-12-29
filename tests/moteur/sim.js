// Simulateur : crée les profils, exécute le vrai moteur (setData → model → makePlan → planX) et sort une fiche par plan
const L0=require('./lib.js');const{ouvrir,page,L,prof,ad,fs,SORTIE}=L0;
const NV={ // ultra débutant … ultra confirmé
 U:{lab:'ultra débutant',vd:27,km:0,can:.5,lg:0,exp:0.5,tW:45,tWE:90},
 D:{lab:'débutant',vd:32,km:14,can:6,lg:6,exp:.5,tW:60,tWE:120},
 I:{lab:'intermédiaire',vd:42,km:30,can:14,lg:14,exp:3,tW:75,tWE:180},
 C:{lab:'confirmé',vd:52,km:55,can:22,lg:22,exp:7,tW:90,tWE:300},
 X:{lab:'ultra confirmé',vd:62,km:90,can:30,lg:30,exp:12,tW:120,tWE:360}};
const OB={base:{k:'base',d:0},k5:{d:5},k10:{d:10},semi:{d:21.0975},mar:{d:42.195},tc:{d:21,tr:1},tl:{d:42,tr:1},u80:{d:80,tr:1},u100:{d:100,tr:1},u160:{d:165,tr:1}};
const RD={plat:0,val:20,mont:50}; // m de D+ par km (trail) ; route : 0, 6, 15
const DAYS={2:[2,6],3:[1,3,6],4:[1,3,5,6],5:[0,1,3,5,6],6:[0,1,2,3,5,6],7:[0,1,2,3,4,5,6]};
const WK={base:[6,12,40],k5:[3,10,40],k10:[4,12,40],semi:[5,14,44],mar:[7,18,52],tc:[5,14,44],tl:[7,18,52],u80:[8,24,56],u100:[10,28,60],u160:[12,32,64]};
function mk(o){const n=NV[o.nv],ob=OB[o.ob],km=Math.min(n.km,o.nd*(o.nv==='X'?18:14)),dp=ob.d?Math.round(ob.d*(ob.tr?[5,20,50]:[0,6,15])[['plat','val','mont'].indexOf(o.re)]/10)*10:0;
 const w=o.wk,s=ad(0);const x=new Date(s+'T12:00Z');x.setUTCDate(x.getUTCDate()+w*7-1);while(x.getUTCDay())x.setUTCDate(x.getUTCDate()+1);const rd=x.toISOString().slice(0,10);
 const lg=Math.min(n.lg,Math.max(1,Math.round(km*.55)));const wdp=ob.tr?Math.round(km*({plat:4,val:14,mont:25}[o.re])/10)*10:0;
 const p=prof({exp:n.exp,age:o.age||34,vd0:n.vd,km,canRun:Math.min(n.can,Math.max(.5,lg)),longest:lg,spw:o.nd,prog:o.prog??2,maxOk:1,amb:1,days:DAYS[o.nd],longDay:6,tWeek:n.tW,tWeekend:ob.d>60?Math.max(300,n.tWE):n.tWE,disc:ob.tr?'trail':'route',dplus:wdp,recs:{},terr:o.re==='plat'?[]:['cotes','sentiers',...(o.re==='mont'?['montagne']:[])],inj:!!o.inj,injNow:!!o.injNow,str:1,refDate:ad(0),...(o.p||{})});
 const lgs=[];if(km>=3){const E=1000/((n.vd*.66+4.6)/.182258)*1.03,lf=Math.min(.55,lg/km);for(let q=0;q<5;q++)for(let k=0;k<o.nd;k++){const d=k===0?km*lf:km*(1-lf)/(o.nd-1);lgs.push({id:'l'+q+'_'+k,date:ad(-(q*7+1+Math.floor(k*7/o.nd))),type:k===0?(ob.tr?'tlong':'longue'):k===1&&'ICX'.includes(o.nv)?'seuil':'footing',dur:Math.round((d+(ob.tr?wdp*(k===0?.5:.5/(o.nd-1))/100:0))*E*(ob.tr?1.1:1)),dist:+d.toFixed(1),dplus:ob.tr?Math.round(wdp*(k===0?.5:.5/(o.nd-1))):0,rpe:k===1&&'ICX'.includes(o.nv)?6:3,done:'oui',ts:1})}}
 const R=ob.k?[]:[{id:'r1',name:'Course',date:rd,prio:'A',status:'inscrit',kind:ob.tr?'trail':'route',dplus:dp,dist:ob.d,target:null}];for(const e of o.races||[])R.push({name:'Autre '+e.id,status:'inscrit',kind:'route',dplus:0,target:null,...e,date:ad(e.w*7-(new Date(s+'T12:00Z').getUTCDay()||7)+7-7)});
 return{o,rd,st:{p,logs:lgs,races:R,sports:[],well:[],hist:[],plan:ob.k?{kind:'base',disc:'route',weeks:w,start:s,created:s,...(o.lt?{lt:o.lt}:{})}:{kind:'race',raceId:'r1',start:s,created:s,...(o.lt?{lt:o.lt}:{})}}}}
// dans la page : fiche complète d'un plan
const inPage=()=>{const X=window.__X,F=window.__F;window.__fiche=(st,T0,full)=>{window.__TODAY=T0;window.__st=JSON.parse(JSON.stringify(st));X('state.p=__st.p;state.logs=__st.logs.map(cleanLog);state.races=__st.races.map(cleanRace);state.plan=__st.plan;state.sports=__st.sports||[];state.well=__st.well||[];M=model();0');return window.__plan()};
 window.__plan=()=>{const M=X('M'),P=M.plan;const base={lvl:M.level,rw:!!M.runwalk,vd:+M.vd.toFixed(2),prog:M.prog,E:Math.round(M.Z.E),T:Math.round(M.Z.T),I:Math.round(M.Z.I),pe:Math.round(M.tr.pe)};if(!P)return{...base,noplan:1};
  const g=M.goal,feas=g.race?X(`feasMsg(${(g.dist||0)+(g.dplus||0)/100},'${g.date}',${+M.p.km||0},${Math.max(+M.p.canRun||0,+M.p.longest||0)},${M.vd})`):'';
  return{...base,feas:feas||'',pred:g.race?X('predictRace(M.goal.race)'):null,vol:{v0:Math.round(P.vol.v0),peak:Math.round(P.vol.peak),need:Math.round(P.vol.need),cap:Math.round(P.vol.cap),lim:P.vol.lim},conf:P.conf.map(c=>c.t),...(q=>({tips:q.map(t=>t.k),plat:q.find(t=>t.k==='plateau')?.t||''}))(X('planTips(M,M.plan,state.plan)')),LG:X('longGoal(M.goal,M)'),
  W:P.weeks.map(w=>({i:w.i,st:w.start,ph:w.phase,k:w.kind,th:w.th||'',dpT:w.dpT||0,fz:w.frozen?1:0,str:(w.str||[]).map(x=>[x.date,x.t,x.focus]),S:w.ses.map(s=>{if(s.t==='course')return{d:s.date,t:'course',r:s.race.id,m:Math.round(X('predictRace')(s.race)/60),km:s.race.dist,dp:s.race.dplus};window.__s=s;const x=X('planX(__s)'),z={};let hx=0;for(const q of x.segs||[]){window.__q=q;const v=X('segDur(__q,M)')/60;z[q.z]=(z[q.z]||0)+v}for(const k in z){z[k]=+z[k].toFixed(1);if(X('WZS').has(k))hx+=z[k]}return{d:s.date,t:s.t,c:X('catOf(__s)'),m:Math.round(x.dur/60)+(s.am||0),km:+(x.km||0).toFixed(1),dp:s.dp||x.dp||0,hx:+hx.toFixed(1),z,n:x.title,note:s.note,rl:s.rl?1:0,nt:(x.notes||[]).join(' ').slice(0,900)}})}))}}};
module.exports={NV,OB,RD,DAYS,WK,mk,inPage,...L0};
if(require.main===module)(async()=>{const[set,part,np]=[process.argv[2],+process.argv[3],+process.argv[4]];const C=require('./cas.js')(set).filter((_,i)=>i%np===part),nav=await ouvrir(),pg=await page(nav,{local:L({p:prof()}),hash:'jour'});await pg.evaluate(inPage);const out=[];
 for(const o of C){const c=mk(o);let r;try{r=await pg.evaluate(([s,t])=>window.__fiche(s,t),[c.st,ad(0)])}catch(e){r={err:e.message.slice(0,300)}}out.push({o,rd:c.rd,p:{km:c.st.p.km,lg:c.st.p.longest,dplus:c.st.p.dplus,tW:c.st.p.tWeek,tWE:c.st.p.tWeekend,lgm:Math.max(0,...c.st.logs.map(l=>l.dur)),hab:Math.round(c.st.logs.reduce((a,l)=>a+l.dur,0)/5)},r})}
 fs.mkdirSync(SORTIE,{recursive:true});fs.writeFileSync(`${SORTIE}/${set}_${part}.json`,JSON.stringify(out));if(pg.errs.length)console.log('ERREURS',pg.errs.slice(0,3));await nav.fermer()})();
