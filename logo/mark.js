// Logo Foulée : un badge de rang hexagonal (jeu, classement) qui porte un F penché vers l'avant (course).
// Le jambage du F est découpé en trois paliers qui montent du violet au cyan (programme, progression, analyse),
// deux traînées de vitesse le précèdent.
// col = {a1,a2,hi,bg} : couleurs fixes, ou variables CSS (var(--a1)…) via markLive pour suivre la palette.
function mark(col,id='fm',{bgFill=null,pad=0}={}){
 const g=id,k=(100-2*pad)/100,T=`translate(${pad} ${pad}) scale(${k})`;
 const H='M50 9 86 30v40L50 91 14 70V30z',F='M30 78V30a6 6 0 0 1 6-6h40l-8 13H44v9h22l-7 11H44v21z';
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Foulée">
<defs>
 <linearGradient id="${g}g" x1="20" y1="85" x2="80" y2="15" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${col.a2}"/><stop offset=".55" stop-color="${col.a1}"/><stop offset="1" stop-color="${col.hi}"/></linearGradient>
 ${bgFill?`<radialGradient id="${g}r" cx="50" cy="38" r="75" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="${col.a2}" stop-opacity=".22"/><stop offset="1" stop-color="${col.a2}" stop-opacity="0"/></radialGradient>`:''}
 <mask id="${g}m" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100"><rect width="100" height="100" fill="#fff"/><rect x="29" y="64" width="16" height="3" fill="#000"/><rect x="29" y="51" width="16" height="3" fill="#000"/></mask>
</defs>
${bgFill?`<rect width="100" height="100" fill="${bgFill}"/><rect width="100" height="100" fill="url(#${g}r)"/>`:''}
<g transform="${T}">
 <path d="${H}" fill="${col.a2}" fill-opacity=".12" stroke="url(#${g}g)" stroke-width="3" stroke-linejoin="round"/>
 <g transform="translate(53 50) scale(.78) skewX(-12) translate(-50 -50)">
  <path d="${F}" fill="url(#${g}g)" mask="url(#${g}m)"/>
  <path d="M10 46h12M8 57h14" stroke="url(#${g}g)" stroke-width="5" stroke-linecap="round" opacity=".6"/>
 </g>
</g></svg>`}
// Version qui suit la palette : couleurs en variables CSS, passées en style (les attributs n'acceptent pas var()).
function markLive(id='fl'){const v=mark({a1:'var(--a1)',a2:'var(--a2)',hi:'var(--hi)',bg:'var(--bg)'},id);
 return v.replace(/<(\w+)([^>]*?)(\/?)>/g,(m,t,a,cl)=>{const st=[];a=a.replace(/\s(fill|stroke|stop-color)="(var\([^"]+\))"/g,(x,k,val)=>{st.push(k+':'+val);return''});return '<'+t+a+(st.length?' style="'+st.join(';')+'"':'')+cl+'>'})}
module.exports={mark,markLive};
