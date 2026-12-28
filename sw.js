// Foulée — cache hors ligne. La version change à chaque mise à jour de l'appli.
const V='foulee-1f61c1983d',CORE=['./','index.html','manifest.webmanifest','icons/icon-192.png','icons/icon-512.png','icons/apple-touch-icon.png'],MEDIA=['media/c4cfa6e2e0.woff2','media/4d65be9c2a.woff2','media/e08602f8d3.woff2','media/eba746a7b0.webp'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>Promise.all([c.addAll(CORE),
 // images et polices : leur nom change avec leur contenu, celles déjà sur le téléphone ne sont pas retéléchargées
 ...MEDIA.map(u=>caches.match(u).then(m=>m?c.put(u,m):c.add(u)))])).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k.startsWith('foulee-')).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 if(u.origin===location.origin){
  // Page : réseau d'abord (mises à jour) ; hors ligne, réponse en erreur ou réseau trop lent (2,5 s) : la copie du téléphone
  if(r.mode==='navigate'){const net=fetch(r).then(res=>{if(!res.ok)throw res;const c=res.clone();e.waitUntil(caches.open(V).then(x=>x.put('index.html',c)));return res}),loc=()=>caches.match('index.html');
   e.waitUntil(net.catch(()=>{}));
   e.respondWith(new Promise((ok,ko)=>{const t=setTimeout(()=>loc().then(m=>m&&ok(m)),2500);net.then(x=>{clearTimeout(t);ok(x)},x=>{clearTimeout(t);loc().then(m=>m?ok(m):x instanceof Response?ok(x):ko(x))})}));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok){const c=res.clone();caches.open(V).then(x=>x.put(r,c))}return res})));return}
 if(u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com'){
  e.respondWith(caches.open('foulee-fonts').then(c=>c.match(r).then(m=>m||fetch(r).then(res=>{c.put(r,res.clone());return res}))))}
});
