#!/usr/bin/env python3
"""Fabrique la version téléphone (PWA) à partir de l'appli Claude, sans la modifier.
Usage : python3 build.py /chemin/vers/coach-course/index.html"""
import sys, os, hashlib, json, subprocess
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
        'nav.tabs{bottom:calc(-1 * var(--sbfix,0px))}'
        '.brand{display:inline-flex;align-items:center;gap:8px}.brand svg{width:34px;height:34px;flex:none}'
        '@media(max-width:480px){.sync{display:none}.brand{gap:6px}.brand svg{width:30px;height:30px}}</style>\n')
assert src.count('</head>') == 1
brand = '<a class="brand" href="#jour">Foulée</a>'
assert src.count(brand) == 1
live = subprocess.check_output(['node', '-e', "process.stdout.write(require(process.argv[1]).markLive('fl'))", os.path.join(OUT, 'logo/mark.js')], text=True)
src = src.replace(brand, '<a class="brand" href="#jour">' + live.replace('role="img" aria-label="Foulée"', 'aria-hidden="true" focusable="false"') + 'Foulée</a>')
html = src.replace(vp, vp + head).replace('</head>', safe + '</head>').replace('</body>', reg + '</body>')
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)

# Icônes d'écran d'accueil (palette Nebula) : dessin dans logo/mark.js, rendu par logo/render.js
import subprocess
NODE_ENV = dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip())
os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)
subprocess.run(['node', os.path.join(OUT, 'logo/render.js'), os.path.join(OUT, 'icons')], check=True, env=NODE_ENV)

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
