const{WK}=require('./sim.js');
module.exports=set=>{const C=[];const nv=['U','D','I','C','X'],ob=['base','k5','k10','semi','mar','tc','tl','u80','u100','u160'],re=['plat','val','mont'];
 if(set==='essai')return[{nv:'I',ob:'semi',re:'plat',nd:4,wk:14,dl:1},{nv:'U',ob:'k5',re:'plat',nd:3,wk:10,dl:1},{nv:'C',ob:'u100',re:'mont',nd:5,wk:28,dl:1}];
 if(set==='tout')for(const o of ob)for(const n of nv)for(const r of (o==='base'?['plat']:re))for(const nd of[2,3,4,5,6,7])for(const dl of[0,1,2])C.push({nv:n,ob:o,re:r,nd,wk:WK[o][dl],dl});
 if(set==='age')for(const o of ob)for(const n of nv)for(const age of[16,55,65,75])C.push({nv:n,ob:o,re:'val',nd:n==='U'||n==='D'?3:5,wk:WK[o][1],dl:1,age});
 if(set==='bless')for(const o of ob)for(const n of nv)for(const j of['inj','injNow'])C.push({nv:n,ob:o,re:'val',nd:n==='U'||n==='D'?3:5,wk:WK[o][1],dl:1,[j]:1,...(j==='injNow'?{inj:1}:{})});
 if(set==='prog')for(const o of ob)for(const n of['I','C','X'])for(const pr of[0,1,3,4])C.push({nv:n,ob:o,re:'val',nd:5,wk:WK[o][1],dl:1,prog:pr});
 if(set==='abc')for(const o of['k10','semi','mar','tl','u80','u100'])for(const n of['D','I','C','X'])for(const k of[0,1,2,3]){const w=WK[o][1],R=[[{id:'b1',prio:'B',dist:10,w:Math.round(w*.4)},{id:'c1',prio:'C',dist:5,w:Math.round(w*.65)}],[{id:'b1',prio:'B',dist:21.1,w:w-4}],[{id:'a2',prio:'A',dist:10,w:Math.round(w*.5)}],[{id:'a2',prio:'A',dist:21.1,w:w+5},{id:'c1',prio:'C',dist:10,w:w-1}]][k];C.push({nv:n,ob:o,re:'val',nd:n==='D'?3:5,wk:w,dl:1,races:R,abc:k})}
 // un plan sur douze, réparti sur tous les profils : passage court
 if(set==='court')return module.exports('tout').filter((_,i)=>i%12===5);
 if(set==='vision')for(const o of ob)for(const n of nv)for(const [nd,dl] of[[3,2],[5,2],[5,1]])for(const lt of['','loin','vite','durer'])C.push({nv:n,ob:o,re:'val',nd,wk:WK[o][dl],dl,lt});
 // tirage croisé, toujours le même : âge × blessure × courses A/B/C × niveau × objectif × relief × séances × délai × mode × objectif à long terme
 if(set==='croise'){let s=20261228;const rd=()=>(s=(s*1103515245+12345)%2147483648)/2147483648,un=a=>a[Math.floor(rd()*a.length)];
  while(C.length<1600){const n=un(nv),o=un(ob),dl=un([0,1,1,2]),w=WK[o][dl],bl=un(['','','inj','injNow']),k=un([0,1,2,3,4]),lt=un(['','','loin','vite','durer']),
    R=o==='base'?[]:[[],[{id:'b1',prio:'B',dist:10,w:Math.round(w*.4)},{id:'c1',prio:'C',dist:5,w:Math.round(w*.65)}],[{id:'b1',prio:'B',dist:21.1,w:w-4}],[{id:'a2',prio:'A',dist:10,w:Math.round(w*.5)}],[{id:'b1',prio:'B',dist:10,w:Math.round(w*.35)},{id:'a2',prio:'A',dist:21.1,w:w+5},{id:'c1',prio:'C',dist:10,w:w-1}]][k].filter(r=>r.w>=2);
   C.push({nv:n,ob:o,re:o==='base'?'plat':un(re),nd:un([2,3,4,5,6,7]),wk:w,dl,age:un([19,34,45,52,60,68,76]),...(bl?{inj:1}:{}),...(bl==='injNow'?{injNow:1}:{}),...(R.length?{races:R,abc:k}:{}),prog:un([0,1,2,2,2,3,4]),...(lt&&w>=24?{lt}:{})})}}
 return C};
