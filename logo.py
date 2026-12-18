import math
def hexpts(cx,cy,r):
    return ' '.join(f'{cx+r*math.cos(math.radians(a)):.2f},{cy+r*math.sin(math.radians(a)):.2f}' for a in range(-90,270,60))
def mark(c, uid='f'):
    """c: dict a1,a2,hi,bg,ink (valeurs CSS : couleurs ou var(--x))"""
    g=f'''<defs>
<linearGradient id="{uid}g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" style="stop-color:{c['a2']}"/><stop offset=".55" style="stop-color:{c['a1']}"/><stop offset="1" style="stop-color:{c['hi']}"/></linearGradient>
<linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" style="stop-color:{c['hi']}"/><stop offset="1" style="stop-color:{c['a2']}"/></linearGradient>
<clipPath id="{uid}c"><path d="M33,28 L67,28 C67,41 55,46 52.2,50 C55,54 67,59 67,72 L33,72 C33,59 45,54 47.8,50 C45,46 33,41 33,28 Z"/></clipPath></defs>'''
    # badge hexagonal (jeu) + 7 crans de semaine (programme)
    s=g+f'<polygon points="{hexpts(50,50,45)}" style="fill:{c["bg"]};stroke:url(#{uid}g)" stroke-width="5" stroke-linejoin="round"/>'
    s+=f'<polygon points="{hexpts(50,50,38.5)}" style="fill:none;stroke:{c["a1"]}" stroke-opacity=".28" stroke-width="1.2" stroke-linejoin="round"/>'
    # sablier
    s+=f'<g clip-path="url(#{uid}c)">'
    # analyse : barres montantes dans le bulbe du haut
    for i,(x,h) in enumerate([(39.5,5),(45.5,8.5),(51.5,12)]):
        s+=f'<rect x="{x}" y="{41-h}" width="4.4" height="{h}" rx="1.2" style="fill:{c["hi"]}" opacity="{.55+.2*i}"/>'
    s+=f'<path d="M58,30.5 L61.5,30.5" style="stroke:{c["hi"]}" stroke-width="0"/>'
    # filet de sable
    s+=f'<rect x="49.3" y="47" width="1.4" height="12" style="fill:url(#{uid}s)"/>'
    # sable rempli : dune / profil de trail
    s+=f'<path d="M31,73 L31,66 C38,66 42,58 50,58.5 C57,59 61,65 69,64 L69,73 Z" style="fill:url(#{uid}g)"/>'
    s+='</g>'
    s+=f'<path d="M33,28 L67,28 C67,41 55,46 52.2,50 C55,54 67,59 67,72 L33,72 C33,59 45,54 47.8,50 C45,46 33,41 33,28 Z" style="fill:none;stroke:{c["ink"]}" stroke-width="2.4" stroke-linejoin="round"/>'
    s+=f'<rect x="29" y="24" width="42" height="4.4" rx="2.2" style="fill:{c["ink"]}"/><rect x="29" y="71.6" width="42" height="4.4" rx="2.2" style="fill:{c["ink"]}"/>'
    # coureur en foulée, devant le sablier
    R=f'style="stroke:{c["bg"]};fill:none" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
    F=f'style="stroke:{c["a1"]};fill:none" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"'
    body='M68,52 L65,62 M67,54 L72.5,57.5 L76,54 M67,54 L62,56 L59,53.5 M65,62 L70.5,65 L69.5,71.5 M65,62 L61,67 L55.5,66.5'
    s+=f'<g transform="translate(-2,-1)"><path d="{body}" {R}/><circle cx="69.6" cy="46.6" r="5.6" style="fill:{c["bg"]}"/>'
    s+=f'<path d="{body}" {F}/><circle cx="69.6" cy="46.6" r="3.6" style="fill:{c["a1"]}"/></g>'
    # rang : chevrons sous le badge
    s+=f'<path d="M42,85.5 L50,81 L58,85.5" style="stroke:{c["hi"]};fill:none" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
    return s
def svg(c,size=None,uid='f',bgsq=None):
    w=f' width="{size}" height="{size}"' if size else ''
    b=f'<rect width="100" height="100" style="fill:{bgsq}"/>' if bgsq else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"{w}>{b}{mark(c,uid)}</svg>'
PAL={'nebula':dict(a1='#278BFF',a2='#914BFF',hi='#39D9FF',bg='#0B0F22',ink='#E8ECFF'),
 'cyber':dict(a1='#FF3CBF',a2='#885CFF',hi='#89E6FF',bg='#0C0A1C',ink='#F1EAFF'),
 'arctic':dict(a1='#5DDCFF',a2='#2466FD',hi='#38E0C1',bg='#08121C',ink='#E6F7FF'),
 'volt':dict(a1='#C7FF35',a2='#F4E84A',hi='#C7FF35',bg='#0D1020',ink='#F4F7E6'),
 'inferno':dict(a1='#FF7A36',a2='#FF426D',hi='#FF7A36',bg='#140A0C',ink='#FFF0E8')}
if __name__=='__main__':
    h='<html><body style="background:#05060d;margin:0;padding:20px;display:grid;grid-template-columns:repeat(5,220px);gap:16px;color:#ccc;font:14px sans-serif">'
    for n,c in PAL.items(): h+=f'<div>{svg(c,200,n)}<br>{n}<br>{svg(c,60,n+"s")}{svg(c,32,n+"t")}</div>'
    open('preview.html','w').write(h+'</body></html>')
