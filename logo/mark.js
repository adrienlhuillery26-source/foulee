// Logo Foulée, « Les foulées » : trois bonds, chacun plus haut que le précédent. Le dernier décolle et porte la couleur.
const B1='M14 74q7.5-17 15 0 11-36 22 0',B2='M51 74q13-56 33-50';
// Marque seule, 100 x 100. b : couleur des deux premiers bonds, h : couleur du dernier (dégradé si tableau).
function mark({b='#fff',h=['#914BFF','#278BFF','#39D9FF'],bg='',id='f',k=1}={}){
 const g=Array.isArray(h),t=k===1?'':` transform="translate(50 50) scale(${k}) translate(-50 -49)"`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="Foulée">`+
 (g?`<defs><linearGradient id="${id}" x1="50" y1="78" x2="86" y2="20" gradientUnits="userSpaceOnUse">${h.map((c,i)=>`<stop offset="${i/(h.length-1)}" stop-color="${c}"/>`).join('')}</linearGradient></defs>`:'')+
 (bg?`<path d="M0 0h100v100H0z" fill="${bg}"/>`:'')+
 `<g fill="none" stroke-width="9.5" stroke-linecap="round" stroke-linejoin="round"${t}><path d="${B1}" stroke="${b}"/><path d="${B2}" stroke="${g?`url(#${id})`:h}"/></g></svg>`}
module.exports={mark};
