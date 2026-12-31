#!/usr/bin/env python3
"""Tests du moteur d'entraînement (vrai code, dans Chromium).
  python3 lancer.py              corrections + 210 plans + 4 coureurs avec imprévus (environ 5 min)
  python3 lancer.py complet      corrections + 2 520 plans + 516 plans particuliers + 1 600 plans croisés (âge × blessure × courses A/B/C × mode) + 600 plans avec objectif à long terme + 30 coureurs × 31 imprévus (environ 55 min) ; la progression est toujours vérifiée
  python3 lancer.py ... --plans  sans les coureurs avec imprévus
  python3 lancer.py ... --noter  enregistre les résultats comme nouvelle référence
Échoue si une correction ne tient plus, ou si un critère compte plus de plans en échec que dans reference.json."""
import json, glob, os, subprocess, sys, collections
ICI = os.path.dirname(os.path.abspath(__file__)); os.chdir(ICI)
from controle_plans import check
SORTIE = os.path.join(ICI, 'sortie'); mode = 'complet' if 'complet' in sys.argv else 'court'; N = 4
def ensemble(cmds):
    for i in range(0, len(cmds), N):
        P = [subprocess.Popen(c) for c in cmds[i:i + N]]
        if any([p.wait() for p in P]): sys.exit('un simulateur s\'est arrêté en erreur')
ko = subprocess.run(['node', 'corrections.js']).returncode
# chaque profil progresse-t-il ? détection des progrès, puis 17 coureurs sur trois courses de suite (2 en passage court)
prg = [['node', 'progression.js', 'detection', '4', '8', '12']] + [['node', 'progression.js', *[str(i) for i in g]] for g in ([1, 5, 9, 13], [2, 6, 10, 14, 0], [3, 7, 11, 15, 16])] if mode == 'complet' else [['node', 'progression.js', 'detection'], ['node', 'progression.js', '0'], ['node', 'progression.js', '10']]
if any([p.wait() for p in [subprocess.Popen(c) for c in prg]]): ko = 1
# couleurs et toucher du graphique de volume, en relief puis à plat
for c in (['frontale:sombre'], ['frontale:sombre', 'plat']): ko = subprocess.run(['node', 'barres.js', *c]).returncode or ko
for f in glob.glob(SORTIE + '/*_[0-9].json') + glob.glob(SORTIE + '/ad/*.json'): os.remove(f)
grp = ['tout', 'age', 'bless', 'prog', 'abc', 'croise', 'vision'] if mode == 'complet' else ['court']
ensemble([['node', 'sim.js', g, str(i), str(N)] for g in grp for i in range(N)])
ref_f = 'reference.json'; ref = json.load(open(ref_f)) if os.path.exists(ref_f) else {}; res = {}
for g in grp:
    X = [x for f in sorted(glob.glob(f'{SORTIE}/{g}_[0-9].json')) for x in json.load(open(f))]; F = [check(x) for x in X]
    C = collections.Counter(k for a in F for k in {q[0] for q in a}); res[g] = {'plans': len(X), 'sans_echec': sum(not a for a in F), 'criteres': dict(C.most_common())}
    print(f"\n{g} : {len(X)} plans, {res[g]['sans_echec']} sans aucun échec")
    old = ref.get(g, {}).get('criteres', {})
    for k, n in C.most_common():
        m = old.get(k, 0); print(f"  {k:30}{n:5}  (référence {m})" + ('   PLUS QU\'AVANT' if n > m and g in ref else ''))
        if n > m and g in ref:
            ko = 1
            x, (_, w, v) = next((x, q) for x, a in zip(X, F) for q in a if q[0] == k); print('       ', x['o'], 'semaine', w, ':', v)
if '--plans' not in sys.argv:
  ensemble([['node', 'adaptation.js', str(i), str(N)] + ([] if mode == 'complet' else ['court']) for i in range(N)])
  t = subprocess.run([sys.executable, 'controle_adaptation.py', 'sortie'], capture_output=True, text=True); print('\nImprévus\n' + (t.stdout or t.stderr))
if '--noter' in sys.argv: ref.update(res); json.dump(ref, open(ref_f, 'w'), ensure_ascii=False, indent=1); print('référence enregistrée')
sys.exit(1 if ko else 0)
