#!/usr/bin/env python3
"""Baut docs/index.html aus docs/einheiten.json. Neueste Einheit oben, Rest als Historie."""
import json, html, datetime, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "docs"
MON = "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split()
E = sorted(json.loads((D / "einheiten.json").read_text(encoding="utf-8")), key=lambda x: x["datum"], reverse=True)
for x in E:
    for k in ("datei", "bild"):
        p = D / x[k]
        if not p.exists():
            raise SystemExit(f"fehlt: {x[k]}")
e = lambda s: html.escape(s, quote=True)
def datum(s):
    d = datetime.date.fromisoformat(s)
    return f"{d.day}. {MON[d.month-1]} {d.year}"
MEEPLE = '<svg class="meeple" viewBox="0 0 44 44" aria-hidden="true"><path d="M22 3a7 7 0 0 1 6.5 9.600C36 15 42 19 42 22.500C42 25 38 25.500 32 25C33 30 38 36 38 39C38 41 37 41.500 35 41.500L26.500 41.500C25 38 23.500 34.500 22 34.500C20.500 34.500 19 38 17.500 41.500L9 41.500C7 41.500 6 41 6 39C6 36 11 30 12 25C6 25.500 2 25 2 22.500C2 19 8 15 15.500 12.600A7 7 0 0 1 22 3Z"/></svg>'
def neu(x):
    return f'''<article class="neu"><a class="bild" href="{e(x["datei"])}" tabindex="-1" aria-hidden="true"><img src="{e(x["bild"])}" alt="" style="object-position:{e(x.get("bildlage","top"))}"></a>
<div class="txt"><p class="meta"><span class="dot" style="background:var(--{e(x["farbe"])})"></span>{e(x["gebiet"])} · {datum(x["datum"])}</p>
<h2>{e(x["titel"])}</h2><p class="lead">{e(x["leitfrage"])}</p>
<p class="chips"><span>{e(x["dauer"])}</span><span>{e(x["format"])}</span></p>
<a class="btn" href="{e(x["datei"])}">Einheit öffnen</a></div></article>'''
def alt(x):
    return f'''<li><a href="{e(x["datei"])}"><img src="{e(x["bild"])}" alt="" loading="lazy" style="object-position:{e(x.get("bildlage","top"))}"><span class="t"><span class="meta"><span class="dot" style="background:var(--{e(x["farbe"])})"></span>{e(x["gebiet"])} · {datum(x["datum"])}</span>
<b>{e(x["titel"])}</b><span class="meta">{e(x["dauer"])} · {e(x["format"])}</span></span></a></li>'''
hist = f'<section><h2 class="h">Frühere Einheiten</h2><ul>{"".join(map(alt, E[1:]))}</ul></section>' if E[1:] else ""
CSS = """
:root{color-scheme:light;--bg:#eef1f4;--surface:#fff;--ink:#15202a;--muted:#586572;--line:#d9e0e7;--chip:#e4e9ee;--accent:#f2b422;--accent-ink:#15202a;--focus:#2b6fd6;--c-quick:#2a9d8f;--c-duo:#e0694a;--c-coop:#3f74cf;--c-strat:#7a5aa6;--c-mini:#3f5c6e;--c-conflict:#b8392f;--c-party:#d99a00}
@media(prefers-color-scheme:dark){:root{color-scheme:dark;--bg:#0e151b;--surface:#17212a;--ink:#e7edf2;--muted:#9babb8;--line:#273440;--chip:#22303b;--focus:#7fb0ff}h1 span{background:linear-gradient(transparent 82%,var(--accent) 82%,var(--accent) 94%,transparent 94%)!important}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:400 16px/1.55 Inter,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:880px;margin:0 auto;padding:40px max(16px,env(safe-area-inset-left)) 48px;display:flex;flex-direction:column;gap:32px}
h1,h2,b{font-family:"Bricolage Grotesque","Avenir Next",sans-serif;font-weight:800;margin:0;text-wrap:balance}
p,ul{margin:0;padding:0}
.eye{display:flex;align-items:center;gap:8px;font-weight:600;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.meeple{width:20px;height:20px;fill:var(--accent)}
header{display:flex;flex-direction:column;gap:12px}
h1{font-size:clamp(40px,10vw,72px);line-height:.98;letter-spacing:-.025em}
h1 span{background:linear-gradient(transparent 62%,var(--accent) 62%,var(--accent) 90%,transparent 90%)}
.neu{background:var(--surface);border:1px solid var(--line);border-radius:22px;overflow:hidden;display:grid}
.neu .bild{display:block;background:#0d1318}.neu img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top}
.neu .txt{padding:24px;display:flex;flex-direction:column;gap:12px;align-items:flex-start}
.neu h2{font-size:clamp(28px,6vw,40px);line-height:1.05;letter-spacing:-.015em}
.lead{font-size:18px;max-width:60ch}
@media(min-width:720px){.neu{grid-template-columns:2fr 3fr}.neu img{height:100%;aspect-ratio:auto;position:absolute;inset:0}.neu .bild{position:relative;min-height:380px}.neu .txt{padding:32px;justify-content:center}}
.meta{display:flex;align-items:center;gap:8px;font-size:13.5px;color:var(--muted);font-weight:500}
.dot{width:10px;height:10px;border-radius:50%;flex:none}
.chips{display:flex;gap:8px}.chips span{background:var(--chip);border-radius:999px;padding:8px 14px;font-size:14px;line-height:1;font-weight:600}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border-radius:12px;background:var(--accent);color:var(--accent-ink);font-weight:600;text-decoration:none}
a:focus-visible{outline:3px solid var(--focus);outline-offset:2px}
section{display:flex;flex-direction:column;gap:16px}.h{font-size:28px}
ul{list-style:none;display:grid;gap:12px}
li a{display:flex;gap:16px;align-items:center;background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:12px;color:inherit;text-decoration:none}
li a:hover{border-color:var(--muted)}li img{width:84px;height:84px;object-fit:cover;object-position:top;border-radius:10px;flex:none}
li .t{display:flex;flex-direction:column;gap:3px;min-width:0}li b{font-size:19px;line-height:1.2}
footer{font-size:13.5px;color:var(--muted);max-width:62ch}
"""
(D / "index.html").write_text(f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Microlearning</title>
<link rel="stylesheet" href="assets/schriften.css"><style>{CSS}</style></head><body><main>
<header><p class="eye">{MEEPLE}Microlearning</p><h1>Jeden Tag <span>eine</span> gute Frage</h1></header>
{neu(E[0])}
{hist}
<footer>Texte, Grafiken und Rechnungen stammen von Claude, einer KI. Fehler sind trotz Prüfung an den Quellen möglich. Die Quellen stehen am Ende jeder Einheit.</footer>
</main></body></html>
''', encoding="utf-8")
print(len(E), "Einheiten, neueste:", E[0]["titel"])
