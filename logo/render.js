// Fabrique les icônes PNG (palette Nebula, l'icône d'écran d'accueil ne peut pas changer de couleur)
const {chromium}=require('playwright');const {mark}=require('./mark.js');const fs=require('fs'),path=require('path');
const N={a1:'#278BFF',a2:'#914BFF',hi:'#39D9FF',bg:'#080B18'};const out=process.argv[2]||path.join(__dirname,'..','icons');
(async()=>{const b=await chromium.launch();const pg=await b.newPage();
 const shot=async(file,size,svg,round)=>{await pg.setViewportSize({width:size,height:size});
  await pg.setContent(`<html><body style="margin:0;background:transparent"><div style="width:${size}px;height:${size}px;${round?'border-radius:22%;overflow:hidden':''}">${svg.replace('<svg ','<svg width="'+size+'" height="'+size+'" ')}</div></body></html>`);
  await pg.screenshot({path:path.join(out,file),omitBackground:true})};
 await shot('icon-192.png',192,mark(N,'a',{bgFill:N.bg,pad:12}),true);
 await shot('icon-512.png',512,mark(N,'b',{bgFill:N.bg,pad:12}),true);
 await shot('maskable-512.png',512,mark(N,'c',{bgFill:N.bg,pad:20}),false);
 await shot('apple-touch-icon.png',180,mark(N,'d',{bgFill:N.bg,pad:12}),false);
 await shot('preview-1024.png',1024,mark(N,'e',{bgFill:N.bg,pad:12}),true);
 await b.close()})();
