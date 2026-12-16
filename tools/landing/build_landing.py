"""Landing pages for the main searches (9 Dec 2026): python3 tools/landing/build_landing.py .  (rebuilds the six pages and their share pictures)
Builds the three landing pages (English + Arabic) from the marble service page's head, header and footer.
Usage: python3 build_landing.py <site root>"""
import re, sys, json, html, os
sys.path.insert(0, os.path.dirname(__file__))
from landing_content import *
from PIL import Image

ROOT = sys.argv[1]
SITE = 'https://al-swaticontracting.com'
FULL_AR = 'شركة السواتي للمقاولات'
esc = lambda s: html.escape(s, quote=True)
def plain(s):  # html -> text for schema
    s = re.sub(r'<bdi dir="ltr">(.*?)</bdi>', LRI + r'\1' + PDI, s)
    return html.unescape(re.sub(r'<[^>]+>', '', s))
def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('<', '\\u003c') + '</script>'

# ---------- section helpers (the classes of the existing service pages) ----------
def hero(eyebrow, h1, lead, img, alt, w, h, btns):
    b = ''.join(btns)
    return (f'<section class="hero short case-hero"><img src="{img}" alt="{esc(alt)}" fetchpriority="high" width="{w}" height="{h}" decoding="async">'
            f'<div class="wrap"><div class="inner"><div class="eyebrow">{eyebrow}</div><h1>{h1}</h1><div class="rule"></div><p>{lead}</p>'
            f'<div class="btns">{b}</div></div></div></section>')
def btn(cls, href, text, ext=False, arrow=True):
    t = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a class="btn {cls}" href="{href}"{t}><span>{text}</span>' + ('<span class="arrow"></span>' if arrow else '') + '</a>'
def head_c(eyebrow, h2, lead=None):
    return f'<div class="center"><div class="eyebrow">{eyebrow}</div><h2>{h2}</h2>' + (f'<p class="lead" style="margin-top:18px">{lead}</p>' if lead else '') + '</div>'
def cards(eyebrow, h2, lead, items, alt=False, sid=None, after=''):
    c = ''.join(f'<div class="card"><span class="num">{i+1:02d}</span><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(items))
    return (f'<section{f" id={chr(34)}{sid}{chr(34)}" if sid else ""} class="{"alt " if alt else ""}bt"><div class="wrap">{head_c(eyebrow, h2, lead)}'
            f'<div class="grid3">{c}</div>{after}</div></section>')
def split(eyebrow, h2, paras, tags, img, alt, w, h, sid=None):
    p = ''.join(f'<p>{x}</p>' for x in paras); t = ''.join(f'<span>{x}</span>' for x in tags)
    return (f'<section{f" id={chr(34)}{sid}{chr(34)}" if sid else ""} class="bt"><div class="wrap split rev"><div><div class="eyebrow">{eyebrow}</div><h2>{h2}</h2>{p}'
            f'<div class="tags">{t}</div></div><div class="media"><img src="{img}" alt="{esc(alt)}" loading="lazy" width="{w}" height="{h}" decoding="async"></div></div></section>')
def table(eyebrow, h2, lead, head, rows, note='', alt=False, sid=None, cls='cmp'):
    th = ''.join(f'<th scope="col">{x}</th>' for x in head)
    tr = ''.join('<tr>' + ''.join((f'<td>{c}</td>') for c in r) + '</tr>' for r in rows)
    return (f'<section{f" id={chr(34)}{sid}{chr(34)}" if sid else ""} class="{"alt " if alt else ""}bt"><div class="wrap">{head_c(eyebrow, h2, lead)}'
            f'<div class="cmp-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>{note}</div></section>')
def systems(eyebrow, h2, lead, keys, lang, alt=True, links=''):
    o = []
    for i, k in enumerate(keys):
        img, w, h, en, ar = SYS[k]; t, p = (ar if lang == 'ar' else en)
        o.append(f'<div class="syscard"><div class="im sys3d" data-sys="{k}" role="img" aria-label="{esc(t)}"><span class="n">{i+1:02d}</span>'
                 f'<img class="poster" src="{img}" alt="{esc(t)}" loading="lazy" width="{w}" height="{h}" decoding="async"><canvas></canvas><div class="s3cap"></div></div>'
                 f'<div class="tx"><h3>{t}</h3><p>{p}</p></div></div>')
    return f'<section class="{"alt " if alt else ""}bt"><div class="wrap">{head_c(eyebrow, h2, lead)}<div class="sys">{"".join(o)}</div>{links}</div></section>'
def taglinks(items):
    s = 'border:1px solid rgba(201,167,74,.6);color:var(--gold);font-size:13px;padding:8px 14px'
    return '<div class="tags" style="margin-top:22px">' + ''.join(f'<a href="{h}" style="{s}">{t}</a>' for h, t in items) + '</div>'
def projects(eyebrow, h2, lead, keys, lang, alt=False):
    pre = '/ar' if lang == 'ar' else ''; more = 'شاهد المشروع' if lang == 'ar' else 'See the project'
    items = []
    for i, k in enumerate(keys):
        slug, et, ed, at, ad = CASES[k]
        items.append(f'<div class="card"><span class="num">{i+1:02d}</span><h3>{at if lang == "ar" else et}</h3><p>{ad if lang == "ar" else ed}</p>'
                     f'<p style="margin-top:14px"><a class="link-gold arrow" href="{pre}/projects/{slug}/">{more} </a></p></div>')
    return f'<section class="{"alt " if alt else ""}bt"><div class="wrap">{head_c(eyebrow, h2, lead)}<div class="grid3">{"".join(items)}</div></div></section>'
def faq(eyebrow, h2, qa, alt=False):
    d = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qa)
    return f'<section id="faq" class="{"alt " if alt else ""}bt"><div class="wrap">{head_c(eyebrow, h2)}<div class="faq">{d}</div></div></section>'
def cta(eyebrow, h2, lead, btns):
    return f'<section class="cta"><div class="wrap center"><div class="eyebrow">{eyebrow}</div><h2>{h2}</h2><p class="lead" style="margin-top:18px">{lead}</p><div class="btns" style="justify-content:center">{"".join(btns)}</div></div></section>'

def matrix_table(lang):
    ar = lang == 'ar'
    head = ['المادة', 'Up-Down', 'C-Channel', 'Kerf', 'Undercut'] if ar else ['Material', 'Up-Down', 'C-Channel', 'Kerf', 'Undercut']
    rows = ''.join(f'<tr><th scope="row">{(m[1] if ar else m[0])}</th>' + ''.join(f'<td>{rng(r, ar)}</td>' for r in m[2:]) + '</tr>' for m in MATRIX)
    th = ''.join(f'<th scope="col">{x}</th>' for x in head)
    swipe = '<p class="est-swipe">اسحب الجدول لرؤية أسعار Kerf وUndercut ←</p>' if ar else '<p class="est-swipe">Swipe the table for Kerf and Undercut prices →</p>'
    return swipe + f'<div class="est-scroll"><table class="est-table est-matrix"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>'

def wa_btn(lang, text):
    return btn('btn-gold', WA, text, ext=True)
def call_btn(lang):
    return btn('btn-line', 'tel:+966511826313', ('اتصل ' + PH_AR) if lang == 'ar' else ('Call ' + PH_EN), arrow=False)

# ---------- the pages ----------

TPL = {'en': open(os.path.join(ROOT, 'marble-installation-riyadh/index.html')).read(), 'ar': open(os.path.join(ROOT, 'ar/marble-installation-riyadh/index.html')).read()}
EST = {'en': open(os.path.join(ROOT, 'stone-cladding-riyadh/index.html')).read(), 'ar': open(os.path.join(ROOT, 'ar/stone-cladding-riyadh/index.html')).read()}
def est_section(lang):
    t = EST[lang]; i = t.find('<section class="alt bt est-home" id="estimator">'); j = t.find('</section>', t.find('</form>', i)) + len('</section>')
    assert i > 0 and j > i
    return t[i:j]

def share_jpg(src, out, focus=0.38):
    im = Image.open(os.path.join(ROOT, src.lstrip('/'))).convert('RGB'); W, H = 1200, 630
    s = max(W / im.width, H / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    top = int(max(0, min(im.height - H, im.height * focus - H / 2))); left = (im.width - W) // 2
    im.crop((left, top, left + W, top + H)).save(os.path.join(ROOT, out.lstrip('/')), 'JPEG', quality=84, optimize=True, progressive=True)

def build(key, lang):
    from landing_pages import PAGES
    P = PAGES[key][lang]; T = PAGES[key]; twin = PAGES[key]['ar' if lang == 'en' else 'en']
    t = TPL[lang]; url = SITE + P['path']; turl = SITE + twin['path']
    en_url = SITE + T['en']['path']
    share = f'/images/share/{T["share"]}.jpg'; share_jpg(T['hero'][0], share, T.get('focus', 0.38))
    title = P['title']; desc = P['desc']
    # ---- head: the template's lines that are not the page's own, then the page's own
    he = t.find('</head>'); head = t[:he]
    keep = []
    for l in head.split('\n'):
        s = l.strip()
        if re.match(r'<(title|meta name="(description|twitter:)|meta property="og:|link rel="(canonical|alternate|preload)")', s): continue
        if s.startswith('<script type="application/ld+json">') and '"@id":"https://al-swaticontracting.com/#business"' not in s: continue
        keep.append(l)
    crumbs = [('الرئيسية' if lang == 'ar' else 'Home', SITE + ('/ar/' if lang == 'ar' else '/'))] + P['crumbs'] + [(P['crumb'], url)]
    schema = [
        {"@context": "https://schema.org", "@type": "Service", "@id": url + "#service", "name": P['service'], "serviceType": P['service_type'], "description": plain(desc),
         "url": url, "inLanguage": lang, "image": SITE + share, "provider": {"@id": SITE + "/#business"},
         "areaServed": [{"@type": "City", "name": "الرياض" if lang == 'ar' else "Riyadh"}, {"@type": "Country", "name": "المملكة العربية السعودية" if lang == 'ar' else "Saudi Arabia"}]},
        {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in P['faq']]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]},
    ]
    own = [f'<title>{esc(title)}</title>', f'<meta name="description" content="{esc(desc)}">', f'<link rel="canonical" href="{url}">',
           f'<link rel="alternate" hreflang="en" href="{SITE + T["en"]["path"]}">', f'<link rel="alternate" hreflang="ar" href="{SITE + T["ar"]["path"]}">',
           f'<link rel="alternate" hreflang="x-default" href="{en_url}">',
           f'<meta property="og:title" content="{esc(title)}">', f'<meta property="og:description" content="{esc(desc)}">', f'<meta property="og:url" content="{url}">',
           '<meta property="og:type" content="website">', f'<meta property="og:site_name" content="{FULL_AR if lang == "ar" else "AL-Swati Contracting"}">',
           f'<meta property="og:locale" content="{"ar_SA" if lang == "ar" else "en_US"}">', f'<meta property="og:locale:alternate" content="{"en_US" if lang == "ar" else "ar_SA"}">',
           f'<meta property="og:image" content="{SITE + share}">', '<meta property="og:image:width" content="1200">', '<meta property="og:image:height" content="630">',
           '<meta property="og:image:type" content="image/jpeg">', f'<meta property="og:image:alt" content="{esc(P["hero_alt"])}">',
           '<meta name="twitter:card" content="summary_large_image">', f'<meta name="twitter:title" content="{esc(title)}">', f'<meta name="twitter:description" content="{esc(desc)}">',
           f'<meta name="twitter:image" content="{SITE + share}">', f'<meta name="twitter:image:alt" content="{esc(P["hero_alt"])}">',
           f'<link rel="preload" as="image" href="{T["hero"][0]}" fetchpriority="high">'] + [ld(o) for o in schema]
    vp = next(i for i, l in enumerate(keep) if 'name="viewport"' in l)
    keep[vp + 1:vp + 1] = own
    head = '\n'.join(keep)
    body = t[he:t.find('<main>')]
    body = re.sub(r'<a class="lang" href="[^"]*">', f'<a class="lang" href="{twin["path"]}">', body)
    main = '<main>\n' + P['main'](lang) + '\n</main>'
    tail = t[t.find('</main>') + len('</main>'):]
    if not T.get('sys3d'): tail = tail.replace('<script src="/assets/sys3d.js" defer></script>\n', '')
    if T.get('calc') and 'estimator.js' not in tail: tail = tail.replace('<script src="/assets/main.js', '<script src="/assets/estimator.js?v=11" defer></script>\n<script src="/assets/main.js', 1)
    if T.get('calc'): tail = re.sub(r'<aside class="calc-band".*?</aside>\n?', '', tail, flags=re.S); body = re.sub(r'<aside class="calc-band".*?</aside>\n?', '', body, flags=re.S)
    page = head + body + main + tail
    out = os.path.join(ROOT, P['path'].lstrip('/'), 'index.html'); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(page)
    return out

if __name__ == '__main__':
    from landing_pages import PAGES
    for k in PAGES:
        for lang in ('en', 'ar'): print(build(k, lang))
