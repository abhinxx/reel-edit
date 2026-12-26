#!/usr/bin/env python3
"""Build W/review/index.html from W/work/review.json: one card per take-line or beat, images inlined.
Usage: python3 review.py <workspace>
review.json: {"title": str, "stage": "takes"|"beats", "items": [{"id", "label", "note", "images": [abs paths]}]}
"""
import base64, html, json, mimetypes, sys
from pathlib import Path

W = Path(sys.argv[1]).expanduser()
data = json.loads((W / "work" / "review.json").read_text())


def img(p):
    p = Path(p)
    if not p.exists():
        return f'<div class="missing">missing: {html.escape(str(p))}</div>'
    mime = mimetypes.guess_type(p.name)[0] or "image/png"
    return f'<img loading="lazy" src="data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}" alt="{html.escape(p.name)}">'


cards = "".join(
    f'<section id="{html.escape(i["id"])}"><header><b>{html.escape(i["id"])}</b>'
    f'<span>{html.escape(i.get("label", ""))}</span></header>'
    f'<p>{html.escape(i.get("note", ""))}</p><div class="imgs">{"".join(img(p) for p in i.get("images", []))}</div></section>'
    for i in data["items"]
)
title = html.escape(data.get("title", "Reel review"))
stage = "Pick a take per line: comment on a row id" if data.get("stage") == "takes" else "Comment on any beat id"
page = f"""<title>{title}</title><meta name="claude:viewport-fit-sides" content="cover">
<style>
:root{{--bg:#f6f4ef;--fg:#1d1d1b;--mut:#6b6a64;--card:#fff;--line:#e3e0d8;--acc:#d9774f}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#151513;--fg:#ecebe6;--mut:#9a988f;--card:#1f1f1c;--line:#33322e}}}}
:root[data-theme="dark"]{{--bg:#151513;--fg:#ecebe6;--mut:#9a988f;--card:#1f1f1c;--line:#33322e}}
body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.45 -apple-system,system-ui,sans-serif}}
main{{max-width:1100px;margin:0 auto;padding-block:20px 60px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}} h1{{font-size:22px;margin:0 0 4px}} .sub{{color:var(--mut);margin:0 0 20px}}
section{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px;margin:0 0 14px}}
header{{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}} header b{{color:var(--acc);font-size:17px}}
p{{margin:6px 0 10px;color:var(--mut)}} .imgs{{display:flex;gap:8px;overflow-x:auto}} img{{max-height:420px;max-width:100%;border-radius:6px}}
.missing{{color:var(--acc)}}
</style><main><h1>{title}</h1><p class="sub">{stage}</p>{cards}</main>"""
out = W / "review" / "index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page)
print(out)
