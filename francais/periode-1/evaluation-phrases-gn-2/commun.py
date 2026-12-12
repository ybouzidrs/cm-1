# Fonctions communes aux évaluations de grammaire G3 / G5 / G6 (niveau habituel et niveau difficile).
import re
def load_css(path):
    css = re.search(r'CSS = """(.*?)"""', open(path).read(), re.S).group(1)
    return css + """
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 5px 8px; }
table.grid th { background: #eee; font-size: 10pt; }
table.grid td.c, table.grid th.c { width: 88px; text-align: center; }
table.grid td.ans { color: #c0392b; font-weight: 700; }
.bx { border: 2px solid #c0392b; border-radius: 4px; padding: 0 3px; color: #c0392b; font-weight: 700; }
.field { display: flex; gap: 6px; align-items: baseline; margin: 6px 0; }
.field .blank { flex: 1; min-width: 0; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=1): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'
def tick(K, rows, heads, first="Phrase"):
    return ('<table class="grid"><tr><th style="text-align:left">' + first + '</th>' + "".join(f'<th class="c">{x}</th>' for x in heads) + '</tr>' +
            "".join(f'<tr><td>{p}</td>' + "".join(f'<td class="c">{box(K, j == k)}</td>' for j in range(len(heads))) + '</tr>' for p, k in rows) + '</table>')
def head(K, css, title, theme, extra_style=""):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}{title}</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{css}</style>' + (f'<style>body{{font-size:10.5pt;line-height:1.33}} .ex{{margin-top:7px}} {extra_style}</style>' if K else '') + '</head><body>']
    h.append(f'<div class="head"><div><div class="theme">{theme}</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation de grammaire"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    return h
def comp_table(K, comps):
    if K: return ''
    return ('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
            + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')
def recap(K, comps):
    if not K: return ''
    return ('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
            '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
            "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c, e, p in comps) +
            '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
def sec(n, title, p): return f'<section class="ex"><h2><span class="n">{n}</span>{title}<span class="pts">… / {p}</span></h2>'
