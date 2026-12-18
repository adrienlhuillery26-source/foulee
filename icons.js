// Rend les PNG à partir des SVG (node icons.js, Playwright requis)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');const D=path.join(__dirname,'icons');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [src,out,s] of [['icon.svg','icon-192.png',192],['icon.svg','icon-512.png',512],['icon.svg','apple-touch-icon.png',180],['icon-maskable.svg','maskable-512.png',512]]){
 await p.setViewportSize({width:s,height:s});await p.setContent(`<style>html,body{margin:0}</style>`+fs.readFileSync(path.join(D,src),'utf8').replace('<svg ',`<svg width="${s}" height="${s}" `));
 await p.screenshot({path:path.join(D,out),omitBackground:false})}
await b.close()})();
