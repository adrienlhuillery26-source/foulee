"""Produit les SVG des icônes d'écran d'accueil (palette Nebula : une icône installée ne peut pas changer de couleur)."""
import os, logo
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'icons')
c=logo.PAL['nebula']
bg='<defs><radialGradient id="r" cx=".5" cy=".42" r=".7"><stop offset="0" stop-color="#1A1650"/><stop offset="1" stop-color="#080B18"/></radialGradient></defs><rect width="100" height="100" fill="url(#r)"/>'
def wrap(scale):
    o=50-50*scale
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{bg}<g transform="translate({o},{o}) scale({scale})">{logo.mark(c,"i")}</g></svg>'
open(os.path.join(OUT,'icon.svg'),'w').write(wrap(.86))
open(os.path.join(OUT,'icon-maskable.svg'),'w').write(wrap(.70))
