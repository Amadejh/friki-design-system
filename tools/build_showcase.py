"""Builds tokens.css and index.html (the browsable showcase) from tokens.json and components/.

Run from the repo root:  python tools/build_showcase.py
"""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
tok = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- tokens.css
def theme_vars(theme):
    out = [f"  --{t['name']}: {t['value'][theme]};" for t in tok["color"]["tokens"]]
    return "\n".join(out)

static = []
for fam, stack in tok["type"]["families"].items():
    static.append(f"  --font-{fam}: {stack};")
for group in ("spacing", "radius", "stroke"):
    for t in tok[group]["tokens"]:
        static.append(f"  --{t['name']}: {t['value']};")

type_classes = []
for g in tok["type"]["groups"]:
    for s in g["styles"]:
        rules = [f"font-family: var(--font-{g['family']})", f"font-size: {s['fontSize']}",
                 f"line-height: {s['lineHeight']}", f"font-weight: {s['fontWeight']}"]
        if s.get("letterSpacing"):
            rules.append(f"letter-spacing: {s['letterSpacing']}")
        if s.get("textTransform"):
            rules.append(f"text-transform: {s['textTransform']}")
        type_classes.append(f".t-{s['name']} {{ {'; '.join(rules)}; }}")

tokens_css = f"""/* Generated from tokens.json by tools/build_showcase.py. Do not edit by hand. */
@import url('vendor/fonts/fonts.css');
:root, [data-theme="dark"] {{
{theme_vars('dark')}
{chr(10).join(static)}
}}
[data-theme="light"] {{
{theme_vars('light')}
}}
{chr(10).join(type_classes)}
"""
(ROOT / "tokens.css").write_text(tokens_css, encoding="utf-8")

# ---------------------------------------------------------------- component cards
REACT = ('<script src="vendor/react.production.min.js"></script>'
         '<script src="vendor/react-dom.production.min.js"></script>')
cards = []
prevs = sorted((ROOT / "components").glob("*/preview.html"), key=lambda p: (p.parent.name != 'Cover', p.parent.name))
for prev in prevs:
    src = prev.read_text(encoding="utf-8")
    hm = re.search(r'height=(\d+)', src); height = int(hm.group(1)) if hm else 240
    sm = re.search(r'subtitle="([^"]*)"', src); subtitle = sm.group(1) if sm else ""
    doc = (f'<!DOCTYPE html><html data-theme="dark"><head><meta charset="utf-8">'
           f'<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="components/bundle.css">'
           f'{REACT}<script src="components/bundle.js"></script></head><body>{src}</body></html>')
    name = prev.parent.name
    wide = ' wide' if name == 'Cover' else ''
    if name == 'Cover' and not subtitle:
        subtitle = 'Naslovna pasica, 960 × 320'
    cards.append(f'''<article class="card{wide}">
  <header><h3>{name}</h3><p>{html.escape(subtitle)}</p></header>
  <iframe title="{name}" style="height:{height + 20}px" srcdoc="{html.escape(doc, quote=True)}"></iframe>
</article>''')

swatches = "\n".join(
    f'<div class="sw"><span style="background:var(--{t["name"]})"></span><b>{t["name"]}</b>'
    f'<code>{t["value"]["dark"]} / {t["value"]["light"]}</code></div>'
    for t in tok["color"]["tokens"])

type_rows = "\n".join(
    f'<div class="ty"><code>{s["name"]}</code><div class="t-{s["name"]}">{html.escape(s.get("sample") or s["name"])}</div></div>'
    for g in tok["type"]["groups"] for s in g["styles"])

page = f'''<!DOCTYPE html>
<html lang="sl" data-theme="dark">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>FRIKI Design System</title>
<link rel="stylesheet" href="tokens.css">
<style>
  body {{ margin: 0; background: var(--surface); color: var(--ink); font-family: var(--font-sans); font-size: 18px; }}
  main {{ max-width: 1100px; margin: 0 auto; padding: var(--space-8, 48px) var(--space-5); }}
  .top {{ display: flex; justify-content: space-between; align-items: center; gap: 16px; }}
  h1 {{ font-family: var(--font-display); text-transform: uppercase; font-size: 48px; margin: 0; }}
  h1 span {{ color: var(--accent); }}
  h2 {{ font-family: var(--font-display); text-transform: uppercase; font-size: 28px; margin: 56px 0 16px;
        padding-top: 12px; border-top: var(--stroke-heavy) solid var(--accent); }}
  p.lead {{ color: var(--ink-muted); max-width: 70ch; }}
  button {{ font: 600 14px var(--font-sans); letter-spacing: .12em; text-transform: uppercase; background: none;
           color: var(--ink); border: var(--stroke-thin) solid var(--border-strong); border-radius: var(--radius-sm); padding: 8px 14px; cursor: pointer; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }}
  .sw {{ background: var(--surface-raised); border: var(--stroke-hair) solid var(--border); border-radius: var(--radius-md); padding: 10px; }}
  .sw span {{ display: block; height: 56px; border-radius: var(--radius-sm); border: var(--stroke-hair) solid var(--border); margin-bottom: 8px; }}
  .sw b {{ display: block; font-size: 16px; }}
  .sw code, .ty code {{ font: 12px var(--font-mono); color: var(--ink-faint); }}
  .ty {{ display: grid; grid-template-columns: 140px 1fr; gap: 16px; align-items: baseline; padding: 12px 0; border-bottom: var(--stroke-hair) solid var(--border); }}
  .cards {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(480px, 1fr)); gap: 16px; align-items: start; }}
  .card {{ background: var(--surface-raised); border: var(--stroke-hair) solid var(--border); border-radius: var(--radius-md); overflow: hidden; }}
  .card header {{ padding: 12px 16px 0; }}
  .card h3 {{ margin: 0; font-family: var(--font-display); text-transform: uppercase; font-size: 18px; }}
  .card p {{ margin: 4px 0 8px; color: var(--ink-muted); font-size: 15px; }}
  .card iframe {{ width: 100%; border: 0; display: block; }}
  .card.wide {{ grid-column: 1 / -1; }}
  .card.wide iframe {{ max-width: 960px; }}
</style>
</head>
<body>
<main>
  <div class="top"><h1>FRIKI <span>Design System</span></h1>
    <button onclick="toggleTheme()">Svetla / temna</button></div>
  <p class="lead">Vizualni sistem študentske organizacije FRIKI (UL FRI) za objave na družbenih omrežjih in tiskana gradiva. Izdelan v Claude Design.
  Pravila znamke so v <a style="color:var(--accent-text)" href="GUIDELINES.md">GUIDELINES.md</a>.</p>
  <h2>Barve</h2>
  <div class="grid">{swatches}</div>
  <h2>Tipografija</h2>
  {type_rows}
  <h2>Komponente</h2>
  <div class="cards">{"".join(cards)}</div>
</main>
<script>
function fit(f) {{ try {{ f.style.height = (f.contentDocument.documentElement.scrollHeight) + 'px'; }} catch (e) {{}} }}
document.querySelectorAll('iframe').forEach(function (f) {{
  f.addEventListener('load', function () {{ fit(f); setTimeout(function () {{ fit(f); }}, 400); }});
}});
function toggleTheme() {{
  var root = document.documentElement;
  var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
  root.setAttribute('data-theme', next);
  document.querySelectorAll('iframe').forEach(function (f) {{
    try {{ f.contentDocument.documentElement.setAttribute('data-theme', next); }} catch (e) {{}}
  }});
}}
</script>
</body>
</html>
'''
(ROOT / "index.html").write_text(page, encoding="utf-8")
print("built tokens.css and index.html with", len(cards), "components")
