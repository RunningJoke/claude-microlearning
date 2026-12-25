#!/usr/bin/env python3
"""Rendert ein Deck (deck.json, deck.css, slides/) als PDF und das Deckblatt als Vorschaubild.
Aufruf: python3 werkzeuge/deck_pdf.py quellen/<ordner> docs/einheiten/<ordner>/<name>.pdf"""
import base64, json, pathlib, sys
from playwright.sync_api import sync_playwright
Q, Z = map(pathlib.Path, sys.argv[1:3])
W = pathlib.Path(__file__).resolve().parent.parent / "docs/assets"
j = json.loads((Q / "deck.json").read_text(encoding="utf-8"))
w, h = {"9:16": (1080, 1920), "16:9": (1920, 1080), "4:3": (1440, 1080)}[j.get("size", "16:9")]
b = lambda f: base64.b64encode((W / f).read_bytes()).decode()
fonts = "".join(f"@font-face{{font-family:'{n}';font-weight:100 900;src:url(data:font/woff2;base64,{b(f)})}}" for n, f in (("Bricolage Grotesque", "bricolage-grotesque.woff2"), ("Inter", "inter.woff2")))
base = f"*{{margin:0}}@page{{size:{w}px {h}px;margin:0}}body{{-webkit-print-color-adjust:exact;font:32px/1.2 Inter,sans-serif}}aside,section[hidden]{{display:none!important}}section{{position:relative;width:{w}px;height:{h}px;overflow:hidden;box-sizing:border-box;break-after:page;break-inside:avoid}}section:last-child{{break-after:auto}}table{{border-collapse:collapse}}th,td{{text-align:left;padding:.35em .6em;border-bottom:2px solid rgba(120,135,150,.45)}}"
body = "".join((Q / f"slides/{i}.html").read_text(encoding="utf-8") for i in j["order"])
page_html = f"<!DOCTYPE html><html lang='de'><head><meta charset='utf-8'><title>{j['title']}</title><style>{fonts}{base}{(Q/'deck.css').read_text(encoding='utf-8')}</style></head><body>{body}</body></html>"
with sync_playwright() as p:
    br = p.chromium.launch(); pg = br.new_page(viewport={"width": w, "height": h})
    pg.set_content(page_html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    zu_lang = pg.evaluate("""()=>[...document.querySelectorAll('section')].filter(s=>{const t=s.getBoundingClientRect().top;return [...s.children].some(c=>c.className!='no'&&c.getBoundingClientRect().bottom-t>s.clientHeight-70)}).map(s=>s.id)""")
    if zu_lang: print("ACHTUNG, Folie zu voll:", zu_lang)
    pg.screenshot(path=str(Z.parent / "vorschau.png"), clip={"x": 0, "y": 0, "width": w, "height": h}, scale="css")
    pg.pdf(path=str(Z), width=f"{w}px", height=f"{h}px", print_background=True)
    br.close()
print("PDF:", Z, len(j["order"]), "Folien")
