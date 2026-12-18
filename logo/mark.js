// Logo Foulée : badge de rang hexagonal (jeu, classement), barres des semaines (programme),
// courbe de progression à nœuds (analyse), flèche qui sort du badge avec traînées de vitesse (course).
// col = {a1,a2,hi,bg} : couleurs fixes, ou variables CSS (var(--a1)…) pour suivre la palette.
function mark(col,id='fm',{bgFill=null,pad=0}={}){
 const g=id,k=(100-2*pad)/100,T=`translate(${pad} ${pad}) scale(${k})`;
 const H='M50 7 87 28.5v43L50 93 13 71.5v-43z',Hi='M50 16 79 33v34L50 84 21 67V33z';
 const L='M21 70 33 61 43 65 50 58';
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Foulée">
<defs>
 <linearGradient id="${g}g" x1="15" y1="88" x2="88" y2="12" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${col.a2}"/><stop offset=".55" stop-color="${col.a1}"/><stop offset="1" stop-color="${col.hi}"/></linearGradient>
 <linearGradient id="${g}b" x1="0" y1="84" x2="0" y2="40" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${col.a1}" stop-opacity="0"/><stop offset="1" stop-color="${col.a1}" stop-opacity=".8"/></linearGradient>
 <radialGradient id="${g}f" cx="50" cy="40" r="55" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${col.a2}" stop-opacity=".28"/><stop offset="1" stop-color="${col.a2}" stop-opacity=".04"/></radialGradient>
 ${bgFill?`<radialGradient id="${g}r" cx="50" cy="45" r="70" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${col.a2}" stop-opacity=".30"/><stop offset="1" stop-color="${col.a2}" stop-opacity="0"/></radialGradient>`:''}
 <clipPath id="${g}c"><path d="${Hi}"/></clipPath>
</defs>
${bgFill?`<rect width="100" height="100" fill="${bgFill}"/><rect width="100" height="100" fill="url(#${g}r)"/>`:''}
<g transform="${T}">
 <path d="${H}" fill="url(#${g}f)" stroke="url(#${g}g)" stroke-width="5" stroke-linejoin="round"/>
 <path d="${Hi}" fill="none" stroke="${col.a1}" stroke-opacity=".35" stroke-width="1.4" stroke-linejoin="round"/>
 <g clip-path="url(#${g}c)">
  <rect x="24" y="68" width="9" height="40" rx="2" fill="url(#${g}b)"/>
  <rect x="35" y="62" width="9" height="40" rx="2" fill="url(#${g}b)"/>
  <rect x="46" y="54" width="9" height="50" rx="2" fill="url(#${g}b)"/>
 </g>
 <path d="${L}" fill="none" stroke="url(#${g}g)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
 <g transform="translate(63 52) scale(1.12)" fill="none" stroke-linecap="round" stroke-linejoin="round">
  <g stroke="url(#${g}g)" stroke-width="5.6"><path d="M4-15-1-2M3-12 9-8 13-12M3-12-3-8-8-11M-1-2 6 3 4 11M-1-2-5 5-13 6"/></g>
  <circle cx="8.5" cy="-21.5" r="5" fill="${col.hi}"/>
 </g>
 <circle cx="33" cy="61" r="3.2" fill="${col.hi}"/>
 <circle cx="43" cy="65" r="3.2" fill="${col.hi}"/>
 <path d="M40 37h9M36 44h8" stroke="url(#${g}g)" stroke-width="2.8" stroke-linecap="round" opacity=".8"/>
 <path d="M42 77 50 72.5 58 77" fill="none" stroke="${col.hi}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>
 <path d="M42 82.5 50 78 58 82.5" fill="none" stroke="${col.hi}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
</g></svg>`}
// Version qui suit la palette : couleurs en variables CSS, passées en style (les attributs n'acceptent pas var()).
function markLive(id='fl'){const v=mark({a1:'var(--a1)',a2:'var(--a2)',hi:'var(--hi)',bg:'var(--bg)'},id);
 return v.replace(/<(\w+)([^>]*?)(\/?)>/g,(m,t,a,cl)=>{const st=[];a=a.replace(/\s(fill|stroke|stop-color)="(var\([^"]+\))"/g,(x,k,val)=>{st.push(k+':'+val);return''});return '<'+t+a+(st.length?' style="'+st.join(';')+'"':'')+cl+'>'})}
module.exports={mark,markLive};
