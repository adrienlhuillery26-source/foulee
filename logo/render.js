// Fabrique les icônes de l'écran d'accueil et les SVG du logo.
const {chromium}=require('playwright');const {mark}=require('./mark.js');const fs=require('fs'),path=require('path');
const BG='#080B18',out=process.argv[2]||path.join(__dirname,'..','icons'),W=(f,s)=>fs.writeFileSync(path.join(__dirname,f),s+'\n');
W('foulee.svg',mark());W('foulee-icone.svg',mark({bg:BG,k:.92}));W('foulee-clair.svg',mark({b:'#101633'}));
W('foulee-mono.svg',mark({b:'currentColor',h:'currentColor'}));
W('foulee-frontale.svg',mark({h:'#ffb845',bg:'#0d2030',k:.92}));W('foulee-couloir.svg',mark({h:'#ffe600',bg:'#1f4be0',k:.92}));W('foulee-relief.svg',mark({h:'#ff6a52',bg:'#14302a',k:.92}));
(async()=>{const b=await chromium.launch();const pg=await b.newPage();
 const shot=async(file,size,svg,round)=>{await pg.setViewportSize({width:size,height:size});
  await pg.setContent(`<html><body style="margin:0;background:transparent"><div style="width:${size}px;height:${size}px;${round?'border-radius:22%;overflow:hidden':''}">${svg.replace('<svg ','<svg width="'+size+'" height="'+size+'" ')}</div></body></html>`);
  await pg.screenshot({path:path.join(out,file),omitBackground:true})};
 await shot('icon-192.png',192,mark({bg:BG,k:.92}),true);
 await shot('icon-512.png',512,mark({bg:BG,k:.92}),true);
 await shot('maskable-512.png',512,mark({bg:BG,k:.74}),false);
 await shot('mono-512.png',512,mark({b:'#fff',h:'#fff',k:.74}),false);
 await shot('apple-touch-icon.png',180,mark({bg:BG,k:.92}),false);
 await b.close()})();
