# Outils communs aux évaluations bilan (moyenne et difficile) : styles et petits éléments de mise en page.
import re
def css(path):
    c = re.search(r'CSS = """(.*?)"""', open(path).read(), re.S).group(1)
    return c + """
table.grid { width: 100%; border-collapse: collapse; }
table.grid td, table.grid th { border: 1.2px solid #555; padding: 6px 8px; vertical-align: top; }
table.grid th { background: #eee; font-size: 10.5pt; }
.qcm { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 22px; }
.qcm .q { font-weight: 700; margin-bottom: 2px; }
.qcm .opts { display: flex; flex-direction: column; gap: 2px; }
.rel { display: grid; row-gap: 9px; align-items: center; }
.rel .dot { text-align: center; font-size: 16pt; }
.doc { border: 1.5px solid #555; border-radius: 8px; padding: 6px 12px; background: #fafafa; font-size: 10.5pt; line-height: 1.5; margin: 4px 0 6px; }
.doc .src { font-size: 9pt; color: #555; text-align: right; }
.doc b.t { display: block; font-size: 10pt; }
.frise { display: grid; grid-template-columns: repeat(8, 1fr); gap: 6px; margin: 6px 0; }
.frise div { border: 1.5px solid #333; border-radius: 6px; padding: 4px; font-size: 9.5pt; text-align: center; min-height: 58px; display: flex; flex-direction: column; justify-content: space-between; }
.frise .num { font-family: "Lilita One", sans-serif; font-size: 13pt; border-top: 1px dotted #333; margin-top: 4px; min-height: 22px; }
.tree { display: grid; justify-items: center; gap: 2px; font-size: 10.5pt; }
.tree .p { border: 1.5px solid #333; border-radius: 6px; padding: 3px 12px; min-width: 190px; text-align: center; }
.tree .sons { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
.tree .sons .p { min-width: 0; }
.err { line-height: 2; }
"""
def B(a, K, c=""): return f'<span class="blank filled ans">{a}</span>' if K else f'<span class="blank {c}"></span>'
def pts(K, t): return f' <span class="bareme">({t})</span>' if K else ''
def box(K, on): return f'<span class="box{" x" if (K and on) else ""}"></span>'
def ans(K, t, n=2): return f'<div class="answer-box">{t}</div>' if K else '<div class="lines">' + '<div class="line"></div>' * n + '</div>'
def relie(K, left, right, sol, lw=170):
    if K:
        return '<ol class="alpha">' + "".join(f'<li><span>•</span><span><b>{left[i]}</b> → <span class="ans">{right[sol[i]]}</span></span></li>' for i in range(len(left))) + '</ol>'
    n = max(len(left), len(right))
    return (f'<div class="rel" style="grid-template-columns:{lw}px 30px 40px 30px 1fr">' + "".join(
        f'<span><b>{left[i] if i < len(left) else ""}</b></span><span class="dot">{"•" if i < len(left) else ""}</span><span></span>'
        f'<span class="dot">{"•" if i < len(right) else ""}</span><span>{right[i] if i < len(right) else ""}</span>' for i in range(n)) + '</div>')
def ex(n, titre, p): return f'<section class="ex"><h2><span class="n">{n}</span>{titre}<span class="pts">… / {p}</span></h2>'
def head(K, CSS, titre, sous):
    h = [f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{"Corrigé · " if K else ""}{titre}</title>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&display=swap">'
         f'<style>{CSS}</style>' + ('<style>body{font-size:10.5pt;line-height:1.38} .ex{margin-top:9px}</style>' if K else '') + '</head><body>']
    h.append(f'<div class="head"><div><div class="theme">{sous}</div>')
    h.append(f'<h1>{"Corrigé et barème &nbsp;<span class=tag>ENSEIGNANT</span>" if K else "Évaluation d’histoire"}</h1>')
    h.append('<div style="margin-top:6px;font-size:10.5pt">Réponses attendues en <b class="ans">rouge</b>. Le barème est indiqué à droite de chaque titre (total : 20 points).</div>' if K else '<div class="ident"><span>Prénom :</span><span>Date :</span></div>')
    h.append('</div><div class="note"><small>Note</small><b>' + ('<em>20</em>' if K else '&nbsp;&nbsp;&nbsp;') + ' / 20</b></div></div>')
    return h
def grille(comps):
    return ('<table class="comp"><tr><th style="text-align:left">Compétences évaluées</th><th>Exercices</th><th class="c">Acquis</th><th class="c">En cours</th><th class="c">Non acquis</th></tr>'
            + "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>' for c, e, _ in comps) + '</table>')
def recap(comps):
    assert sum(float(p.replace(",", ".")) for _, _, p in comps) == 20
    return ('<section class="ex" style="margin-top:8px"><h2><span class="n">✓</span>Récapitulatif du barème<span class="pts">20</span></h2>'
            '<table class="comp" style="font-size:9pt;margin-top:4px"><tr><th style="text-align:left">Compétence</th><th>Exercices</th><th>Points</th></tr>' +
            "".join(f'<tr><td>{c}</td><td style="text-align:center">{e}</td><td style="text-align:center">{p}</td></tr>' for c, e, p in comps) +
            '</table><p class="bareme" style="margin-top:6px">Repère possible : compétence acquise si au moins 75 % des points, en cours entre 40 % et 75 %, non acquise en dessous.</p></section>')
