#!/usr/bin/env python3
"""Génère les fichiers dérivés depuis conseiller.js (la seule source du code) :
- conseiller.user.js : script utilisateur (Tampermonkey, Violentmonkey)
- bookmarklet-auto.txt : favori qui charge conseiller.js depuis GitHub Pages à chaque clic (toujours à jour)
- bookmarklet.txt    : favori autonome, version figée (le code entier dans l'adresse)
- index.html         : page d'installation, depuis dev/page-install.html
Usage : python3 dev/outils/build.py <version>   (ex. 2.1)
"""
import subprocess, html, pathlib, re, sys, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[2]
# version obligatoire, au format 2.30 : sans elle, la source recevrait 0.0, que Tampermonkey ne mettrait jamais à jour
if len(sys.argv) < 2 or not re.fullmatch(r'\d+\.\d+', sys.argv[1]):
    sys.exit('Usage : python3 dev/outils/build.py <version>, au format 2.30')
version = sys.argv[1]
# la version affichée par le panneau est écrite dans la source, à partir du seul argument de ce script
src = re.sub(r"const VERSION = '[^']*';", f"const VERSION = '{version}';", (ROOT / 'conseiller.js').read_text(encoding='utf-8'), count=1)
(ROOT / 'conseiller.js').write_text(src, encoding='utf-8')

# @namespace garde l'ancien propriétaire (05/12/2026) : avec @name, c'est l'identité du script pour Tampermonkey et
# Violentmonkey, pas une adresse ; le changer ferait installer un second script à côté du premier
header = f"""// ==UserScript==
// @name         Conseiller — Taxe au Giga
// @namespace    https://github.com/actarus314/conseiller-taxe-giga
// @version      {version}
// @description  Indique le meilleur bonus à acheter dans Taxe au Giga. Ne clique et n'achète rien.
// @match        https://taxe-au-giga.fr/*
// @grant        none
// @noframes
// @run-at       document-idle
// @downloadURL  https://raw.githubusercontent.com/bowler-hats/conseiller-taxe-giga/prod/conseiller.user.js
// @updateURL    https://raw.githubusercontent.com/bowler-hats/conseiller-taxe-giga/prod/conseiller.user.js
// ==/UserScript==
"""
(ROOT / 'conseiller.user.js').write_text(header + src, encoding='utf-8')

# favori figé : code compressé par terser (dev/tests, version épinglée : `npm ci` dans dev/tests), puis encodage d'adresse
TERSER = ROOT / 'dev' / 'tests' / 'node_modules' / 'terser'
if not TERSER.exists():
    sys.exit('terser absent : lancer `npm ci --ignore-scripts` dans dev/tests, puis relancer la construction')
JS = "const t = require(process.argv[1]); let s = ''; process.stdin.on('data', d => s += d).on('end', async () => " \
     "process.stdout.write((await t.minify(s, { compress: { passes: 2 }, mangle: true, format: { comments: false } })).code));"
code = subprocess.run(['node', '-e', JS, str(TERSER)], input=src, capture_output=True, text=True, check=True).stdout
# caractères laissés en clair : ceux qu'une adresse admet tels quels (RFC 3986), hors % et # qui changeraient son sens
bm = 'javascript:' + urllib.parse.quote(code, safe="()=>,;:'*!~-_./?@$&+")
(ROOT / 'bookmarklet.txt').write_text(bm + '\n', encoding='utf-8')

# favori à jour : le paramètre change chaque minute, ce qui contourne le cache de 10 min de Pages
PAGES = 'https://bowler-hats.github.io/conseiller-taxe-giga/conseiller.js'
auto = ("javascript:(()=>{if(location.hostname!=='taxe-au-giga.fr')return alert('Conseiller : à lancer sur taxe-au-giga.fr');fetch('" + PAGES + "?m='+Math.floor(Date.now()/6e4))"
        ".then(r=>{if(!r.ok)throw r.status;return r.text()}).then(eval)"
        ".catch(e=>alert('Conseiller : chargement impossible depuis GitHub Pages ('+e+')'))})()")
(ROOT / 'bookmarklet-auto.txt').write_text(auto + '\n', encoding='utf-8')

tpl = (ROOT / 'dev' / 'page-install.html').read_text(encoding='utf-8')
page = (tpl.replace('__BM_AUTO__', html.escape(auto, quote=True)).replace('__BM__', html.escape(bm, quote=True))
        .replace('__VERSION__', version))
(ROOT / 'index.html').write_text(page, encoding='utf-8')
print(f'v{version} : conseiller.user.js, bookmarklet-auto.txt ({len(auto)} car.), bookmarklet.txt ({len(bm)} car.), index.html')
