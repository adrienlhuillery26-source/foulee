#!/usr/bin/env python3
"""Fabrique la version téléphone (PWA) à partir de l'appli Claude, sans la modifier.
Usage : python3 build.py /chemin/vers/coach-course/index.html"""
import sys, os, hashlib, json, math
from PIL import Image, ImageDraw
OUT = os.path.dirname(os.path.abspath(__file__))
src = open(sys.argv[1], encoding='utf-8').read()
BG, ACC, ACC2 = '#080B18', '#6CB0FF', '#C7FF35'

head = ('\n<link rel="manifest" href="manifest.webmanifest">'
        f'\n<meta name="theme-color" content="{BG}">'
        '\n<meta name="mobile-web-app-capable" content="yes">'
        '\n<meta name="apple-mobile-web-app-capable" content="yes">'
        '\n<meta name="apple-mobile-web-app-status-bar-style" content="black">'
        '\n<meta name="apple-mobile-web-app-title" content="Foulée">'
        '\n<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">'
        '\n<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">')
vp = '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
assert src.count(vp) == 1 and src.count('</body>') == 1
reg = ("<script>/* iPhone installé : si la hauteur annoncée oublie la barre d'état, la barre du bas est recalée en bas de l'écran */"
       "(function(){if(!navigator.standalone)return;var p=document.createElement('div');"
       "p.style.cssText='position:fixed;top:0;left:0;width:0;height:0;padding-top:env(safe-area-inset-top,0px);visibility:hidden;pointer-events:none';"
       "document.body.appendChild(p);var f=function(){var t=p.offsetHeight,g=screen.height-innerHeight,"
       "ok=innerWidth<innerHeight&&t>0&&Math.abs(g-t)<=4;document.documentElement.style.setProperty('--sbfix',ok?g+'px':'0px')};"
       "f();addEventListener('resize',f);addEventListener('orientationchange',function(){setTimeout(f,300)})})();</script>\n"
       "<script>/* version téléphone : fonctionnement hors ligne */"
       "if('serviceWorker' in navigator&&window.top===window.self&&!/(^|\\.)claude\\.ai$/.test(location.hostname))"
       "addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));</script>\n")
safe = ('<style>/* version téléphone : l\'en-tête passe sous la barre d\'état de l\'iPhone */'
        'header.top{padding-top:env(safe-area-inset-top,0px)}'
        'nav.tabs{bottom:calc(-1 * var(--sbfix,0px))}</style>\n')
assert src.count('</head>') == 1
html = src.replace(vp, vp + head).replace('</head>', safe + '</head>').replace('</body>', reg + '</body>')
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)

# Icône originale : piste montante et point d'arrivée
def icon(size, pad=0.0, round_=True):
    S = 1024; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if round_: d.rounded_rectangle([0, 0, S-1, S-1], radius=int(S*.22), fill=BG)
    else: d.rectangle([0, 0, S, S], fill=BG)
    k = 1 - 2*pad; o = S*pad
    P = lambda x, y: (o + x*S*k, o + y*S*k)
    pts = [P(.22 + .54*t, .74 - .40*t + .12*math.sin(t*math.pi*1.6)) for t in [i/400 for i in range(401)]]
    w = S*.0375*k
    for p in pts: d.ellipse([p[0]-w, p[1]-w, p[0]+w, p[1]+w], fill=ACC)
    for p in (pts[0],): r = S*.0375*k; d.ellipse([p[0]-r, p[1]-r, p[0]+r, p[1]+r], fill=ACC)
    e = pts[-1]; r = S*.085*k; d.ellipse([e[0]-r, e[1]-r, e[0]+r, e[1]+r], fill=ACC2)
    return im.resize((size, size), Image.LANCZOS)
os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)
icon(192).save(os.path.join(OUT, 'icons/icon-192.png'))
icon(512).save(os.path.join(OUT, 'icons/icon-512.png'))
icon(512, pad=.1, round_=False).save(os.path.join(OUT, 'icons/maskable-512.png'))
icon(180, round_=False).convert('RGB').save(os.path.join(OUT, 'icons/apple-touch-icon.png'))

man = {"name": "Foulée", "short_name": "Foulée", "lang": "fr", "start_url": "./", "scope": "./",
       "display": "standalone", "orientation": "portrait", "background_color": BG, "theme_color": BG,
       "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                 {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                 {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1))

ver = hashlib.sha256(html.encode()).hexdigest()[:10]
sw = open(os.path.join(OUT, 'sw.tmpl.js'), encoding='utf-8').read().replace('__VER__', ver)
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
print('version', ver)
