#!/usr/bin/env python3
"""AL-Swati Instagram slides in the house style (Brand book in the agents handbook, owner 13 Dec 2026).

Every Instagram post is made with this script, so the grid looks like one premium company:
charcoal #1a1a1a, gold #c9a74a, white text, Tajawal type, a thin gold frame, the white logo.
The company's own photos are used as they are (or as tidied by the Photo studio): never drawn over, never generated.

  python3 tools/brand/ig.py project --photos a.jpg b.jpg c.jpg --title "تركيب حجر الرياض الأصفر لثلاث فلل" \
      --place "الدرعية · 2026" --en "Mechanical stone cladding · Diriyah" --out out/diriyah
  python3 tools/brand/ig.py tip --series "غلطة شائعة" --text "لا تعبّي فواصل الحجر بالأسمنت" --en "Never fill stone joints with mortar" --out out/tip1

Makes 1080 x 1350 JPEGs (4:5): <out>-1.jpg (cover), <out>-2.jpg … (one per further photo), and <out>-end.jpg (closing card).
Needs Python Playwright with Chromium (the agents' sessions have it). Run from the website repo root.
"""
import argparse, base64, html, mimetypes, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONT_B = ROOT / "tools/consultants/fonts/Tajawal-Bold.ttf"
FONT_R = ROOT / "tools/consultants/fonts/Tajawal-Regular.ttf"
LOGO = ROOT / "images/logo/horizontal/dark.png"  # white logo for dark grounds
W, H = 1080, 1350
CHAR, GOLD, INK = "#1a1a1a", "#c9a74a", "#f5f5f5"


def data_url(p: pathlib.Path) -> str:
    mt = mimetypes.guess_type(str(p))[0] or "image/jpeg"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()


def page(body: str) -> str:
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:T;src:url('{data_url(FONT_R)}');font-weight:400}}
@font-face{{font-family:T;src:url('{data_url(FONT_B)}');font-weight:700}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;background:{CHAR};font-family:T,sans-serif;color:{INK};overflow:hidden}}
.s{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.ph{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;inset:0;background:linear-gradient(to top,rgba(20,20,20,.94) 0%,rgba(20,20,20,.62) 30%,rgba(20,20,20,0) 56%)}}
.top{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(20,20,20,.55) 0%,rgba(20,20,20,0) 18%)}}
.frame{{position:absolute;inset:34px;border:1.5px solid rgba(201,167,74,.9);pointer-events:none}}
.logo{{position:absolute;top:70px;left:72px;width:230px}}
.logo.s2{{top:auto;bottom:70px;left:72px;width:150px;opacity:.78}}
.txt{{position:absolute;right:80px;left:80px;bottom:96px;direction:rtl;text-align:right}}
.tag{{font-size:30px;color:{GOLD};font-weight:700;letter-spacing:.5px}}
.title{{font-size:66px;line-height:1.18;font-weight:700;margin-top:14px}}
.rule{{width:88px;height:3px;background:{GOLD};margin:28px 0 22px auto}}
.en{{direction:ltr;text-align:right;font-size:25px;letter-spacing:3px;text-transform:uppercase;color:#d9d9d9}}
.card{{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 20%,#262626 0%,{CHAR} 60%)}}
.series{{position:absolute;top:120px;right:90px;left:90px;direction:rtl;text-align:right;font-size:34px;font-weight:700;color:{GOLD}}}
.big{{position:absolute;top:330px;right:90px;left:90px;direction:rtl;text-align:right;font-size:84px;line-height:1.2;font-weight:700}}
.big .en{{margin-top:40px;font-size:28px}}
.foot{{position:absolute;bottom:84px;left:90px;right:90px;display:flex;align-items:center;justify-content:space-between}}
.foot img{{width:200px}}.foot span{{font-size:24px;color:#bdbdbd;letter-spacing:1px}}
.end{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:42px;text-align:center}}
.end img{{width:430px}}.end .l1{{font-size:52px;font-weight:700;direction:rtl}}.end .l2{{font-size:30px;color:{GOLD};direction:rtl}}
.end .l3{{font-size:24px;letter-spacing:4px;color:#bdbdbd;text-transform:uppercase}}
</style></head><body><div class="s">{body}</div></body></html>"""


def render(pages: list[tuple[str, str]]):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for out, doc in pages:
            pg.set_content(doc, wait_until="load")
            pg.wait_for_timeout(150)
            pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
            pg.screenshot(path=out, type="jpeg", quality=90, clip={"x": 0, "y": 0, "width": W, "height": H})
            print(out)
        b.close()


def esc(s: str) -> str:
    return html.escape(s or "")


def closing() -> str:
    return page(f"""<div class="card"></div><div class="frame"></div><div class="end">
<img src="{data_url(LOGO)}"><div class="l1">تركيب حجر ميكانيكي بالرياض</div>
<div class="l2">احسب تكلفة واجهتك · الرابط في البايو</div><div class="l3">Experience since 1994 · al-swaticontracting.com</div></div>""")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("kind", choices=["project", "tip"])
    a.add_argument("--photos", nargs="*", default=[])
    a.add_argument("--title", default="")
    a.add_argument("--place", default="")
    a.add_argument("--en", default="")
    a.add_argument("--series", default="")
    a.add_argument("--text", default="")
    a.add_argument("--out", required=True)
    a.add_argument("--no-end", action="store_true")
    o = a.parse_args()
    logo = data_url(LOGO)
    pages = []
    if o.kind == "project":
        if not o.photos:
            sys.exit("project needs --photos")
        first = data_url(pathlib.Path(o.photos[0]))
        pages.append((f"{o.out}-1.jpg", page(f"""<img class="ph" src="{first}"><div class="top"></div><div class="shade"></div><div class="frame"></div>
<img class="logo" src="{logo}"><div class="txt"><div class="tag">{esc(o.place)}</div><div class="title">{esc(o.title)}</div>
<div class="rule"></div><div class="en">{esc(o.en)}</div></div>""")))
        for i, ph in enumerate(o.photos[1:], start=2):
            pages.append((f"{o.out}-{i}.jpg", page(f"""<img class="ph" src="{data_url(pathlib.Path(ph))}"><div class="frame"></div><img class="logo s2" src="{logo}">""")))
    else:
        pages.append((f"{o.out}-1.jpg", page(f"""<div class="card"></div><div class="frame"></div><div class="series">{esc(o.series)}</div>
<div class="big">{esc(o.text)}<div class="en">{esc(o.en)}</div></div>
<div class="foot"><img src="{logo}"><span>al-swaticontracting.com</span></div>""")))
    if not o.no_end:
        pages.append((f"{o.out}-end.jpg", closing()))
    render(pages)


if __name__ == "__main__":
    main()
