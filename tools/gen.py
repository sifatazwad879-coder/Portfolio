# -*- coding: utf-8 -*-
"""Static generator for github.io/Portfolio: one home page plus one page per role.
Content comes from data.py next to this file. Usage: python3 tools/gen.py <site root>"""
import hashlib, html, os, sys
import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
P_ = D.PERSON
EMAIL = P_["email"]
PHONE = P_["phone"]
PHONE_RAW = "+8801895639106"
WA = "https://wa.me/8801895639106"
LI = "https://www.linkedin.com/in/azwad-sifat-24986b451/"
LI_TXT = P_["linkedin"]


def e(t):
    return html.escape(t, quote=True)


def rich(t):
    """escape, but keep <b>…</b>"""
    return e(t).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")


def asset_v(name):
    """short hash so browsers fetch the new CSS/JS after a change"""
    src = open(os.path.join(HERE, name), "rb").read() + open(os.path.abspath(__file__), "rb").read()
    return hashlib.sha1(src).hexdigest()[:8]


def slug(r):
    return r["slug"]


def num(r):
    return r["num"]


# ---------------------------------------------------------------- icons
ICON_DOC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICON_LI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l1.7-4.6A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c.3 2.2 2.3 4.3 4.6 4.8l1.2-1.2 1.7.8-.4 1.6c-3.4.4-7.4-3.3-7.4-7.1l1.6-.4.8 1.7z"/></svg>'
ICON_BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'

def chips(items):
    return "".join(f'<span class="chip">{e(i)}</span>' for i in items)


# ---------------------------------------------------------------- shared blocks


def head(title, desc, root, canonical, theme="home"):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{e(canonical)}">
<link rel="canonical" href="{e(canonical)}">
<meta name="theme-color" content="{_mix("#06080c", THEMES[theme][3], .045)}">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="{root}assets/site.css?v={asset_v("ref.css")}">
{theme_css(theme)}
</head>
<body>
'''


def hero(role_parts, pitch, ctas):
    rp = '<span class="sep"> · </span>'.join(f"<span>{e(p)}</span>" for p in role_parts)
    return f'''<header class="hero" id="top">
  <canvas id="sky" aria-hidden="true"></canvas>
  <div class="hero-inner wrap">
    <div class="planet-space" aria-hidden="true"></div>
    <h1 class="hero-name">{e(P_["name"])}</h1>
    <p class="hero-role">{rp}</p>
    <p class="hero-pitch">{pitch}</p>
    <div class="ctas">{ctas}</div>
    <p class="status"><span class="pulse" aria-hidden="true"></span>Open to remote roles · UTC+6, works any time zone</p>
  </div>
</header>
'''


def sec(id_, eyebrow, h2, body, p=None):
    pp = f"<p>{p}</p>" if p else ""
    return f'''<section id="{id_}" aria-labelledby="{id_}-h">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">{eyebrow}</span><h2 id="{id_}-h">{h2}</h2>{pp}</div>
    {body}
  </div>
</section>
'''


def contact_block(lead, footer_right, extra=""):
    btns = (f'<a class="btn primary" href="mailto:{EMAIL}">{ICON_MAIL}Email me</a>'
            f'<a class="btn" href="{LI}" target="_blank" rel="noopener">{ICON_LI}LinkedIn</a>'
            f'<a class="btn" href="{WA}" target="_blank" rel="noopener">{ICON_WA}WhatsApp</a>')
    return f'''<section id="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <div class="contact">
      <div>
        <span class="eyebrow">Contact</span>
        <h2 id="contact-h" style="margin-top:10px">Let's scale what works.</h2>
        <p class="lead">{lead}</p>
        <div class="ctas">{btns}</div>
      </div>
      <dl class="rows">
        <div class="row"><dt>Email</dt><dd id="email"><a href="mailto:{EMAIL}">{EMAIL}</a></dd><button class="copy" type="button" data-copy="{EMAIL}" data-target="email">Copy</button></div>
        <div class="row"><dt>Phone</dt><dd id="phone">{e(PHONE)}</dd><button class="copy" type="button" data-copy="{PHONE_RAW}" data-target="phone">Copy</button></div>
        <div class="row"><dt>WhatsApp</dt><dd><a href="{WA}" target="_blank" rel="noopener">wa.me/8801895639106</a></dd><span></span></div>
        <div class="row"><dt>LinkedIn</dt><dd><a href="{LI}" target="_blank" rel="noopener">{e(LI_TXT)}</a></dd><span></span></div>
        <div class="row"><dt>Based in</dt><dd>{e(P_["location"])} · UTC+6</dd><span></span></div>
      </dl>
    </div>
    {extra}
    <footer><span>© 2026 {e(P_["name"])}</span><span>{footer_right}</span></footer>
  </div>
</section>
'''


def dock(cv_html, links):
    ls = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in links)
    return f'''<nav class="dock" aria-label="Sections">
  {cv_html}
  <div class="dock-links">{ls}</div>
</nav>
'''


def tail(root):
    return f'<script src="{root}assets/site.js?v={asset_v("ref.js")}" defer></script>\n</body>\n</html>\n'


def capabilities_card(groups):
    body = "".join(f'<h4 class="grp">{e(t)}</h4><ul class="ticks">' + "".join(f"<li>{rich(x)}</li>" for x in items) + "</ul>"
                   for t, items in groups)
    return f'<article class="tile role"><h3>Capabilities</h3>{body}</article>'


def bring_block(items):
    return '<div class="results bring">' + "".join(
        f'<article class="tile kpi"><div class="num">{e(b)}</div><div class="what">{e(l)}</div><div class="sub">{e(s)}</div></article>'
        for b, l, s in items) + "</div>"


def methods_block(items):
    return '<div class="methods">' + "".join(f'<article class="tile"><h3>{e(n)}</h3><p>{e(d)}</p></article>' for n, d in items) + "</div>"


def training_block(keys):
    span = 3 - len(keys) % 3
    tiles = "".join(training_tile(k) for k in keys)
    return (f'<div class="funnels">{tiles}<article class="tile edge span{span}"><span class="eyebrow">Analytical edge</span>'
            f'<h4>Market analysis</h4><p>{e(D.EDGE)}</p></article></div>')


TRAIN_P = "Studied through <b>Digital Launchpad</b> by Iman Gadzhi, an online training platform for digital marketing, sales and e-commerce."


def skills_block(core, tool_groups, extra_left=""):
    tools = "".join(f'<div><h3>{e(g)}</h3><div class="chips">{chips(ts)}</div></div>' for g, ts in tool_groups)
    langs = "".join(f"<li>{e(n)} <span>{e(l)}</span></li>" for n, l in D.LANGS)
    certs = "".join(f"<li>{e(c)}</li>" for c in D.CERTS)
    style = "".join(f"<li>{e(s)}</li>" for s in D.STYLE)
    return f'''<div class="skills">
  <article class="tile"><h3>Core skills</h3><ul class="ticks cols" style="margin-top:0">{"".join(f"<li>{e(s)}</li>" for s in core)}</ul></article>
  <article class="tile stack">{tools}</article>
  <article class="tile stack">
    <div><h3>Certifications</h3><ul class="plain">{certs}</ul></div>
    <div><h3>Education</h3><ul class="plain"><li>{e(D.EDU)}</li></ul></div>
    <div><h3>Languages</h3><ul class="plain">{langs}</ul></div>
  </article>
  <article class="tile"><h3>How I work</h3><ul class="ticks" style="margin-top:0">{style}</ul>{extra_left}</article>
</div>'''


def role_pick(r, root):
    return (f'<a class="tile pick" style="--acc:{THEMES[num(r)][1]}" href="{root}roles/{slug(r)}/">'
            f'<span class="pick-n">{num(r)}</span>'
            f'<span class="pick-body"><h3>{e(r["role"])}</h3><span class="pick-sub">{e(r["sub"])}</span></span>'
            f'<span class="pick-go" aria-hidden="true">→</span></a>')


BASE = "https://sifatazwad879-coder.github.io/Portfolio/"

# ---------------------------------------------------------------- palettes
# accent = results / active states / satellite; ice = planet dots & secondary data; glow = planet halo
THEMES = {
    "home":  ("Aurora mint",   "#5eead4", "#bfd6ff", "#7aa0ff"),
    "01": ("Electric blue",    "#60a5fa", "#c9dcff", "#4f7dff"),
    "02": ("Ember",            "#fb923c", "#ffdcc0", "#ff7a3d"),
    "03": ("Emerald",          "#34d399", "#c6f3de", "#2fbf8a"),
    "04": ("Champagne gold",   "#f2c14e", "#f8e6b8", "#d69a2d"),
    "05": ("Lagoon cyan",      "#22d3ee", "#c3eff8", "#1fb3d6"),
    "06": ("Hot pink",         "#f472b6", "#fbd3e8", "#e9569e"),
    "07": ("Lime",             "#a3e635", "#e0f5bf", "#86c42a"),
    "08": ("Ultraviolet",      "#c084fc", "#e9d6ff", "#9b5cf6"),
    "09": ("Indigo",           "#818cf8", "#d5d9ff", "#6366f1"),
    "10": ("Coral red",        "#fb7185", "#ffd3da", "#f43f5e"),
    "11": ("Sunflower",        "#fde047", "#fdf5bd", "#d9b514"),
    "12": ("Copper",           "#dca27c", "#f3dccb", "#b8734a"),
}


def _rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _mix(base, tint, t):
    b, c = _rgb(base), _rgb(tint)
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(b, c))


def theme_css(key):
    _, acc, ice, glow = THEMES[key]
    a, i, g = _rgb(acc), _rgb(ice), _rgb(glow)
    return (f'<style>:root{{--mint:{acc};--mint-rgb:{a[0]},{a[1]},{a[2]};--mint-soft:rgba({a[0]},{a[1]},{a[2]},.14);'
            f'--ice:{ice};--ice-rgb:{i[0]},{i[1]},{i[2]};--ice-soft:rgba({i[0]},{i[1]},{i[2]},.22);--glow-rgb:{g[0]},{g[1]},{g[2]};'
            f'--night:{_mix("#06080c", glow, .045)};--panel:{_mix("#0d121a", glow, .06)};--panel-2:{_mix("#151c27", glow, .08)};'
            f'--line:{_mix("#1b2431", glow, .09)};--line-2:{_mix("#2a3546", glow, .12)}}}</style>')

# ---------------------------------------------------------------- pages


def home():
    root = ""
    pitch = ("I write the ads and read the numbers. I'm trained in <b>paid media, direct-response copy, email, funnels, sales, e-commerce and no-code</b>. "
             "Pick the role you're hiring for and see what I bring to it.")
    ctas = ('<a class="btn primary" href="#roles">See roles</a>'
            f'<a class="btn" href="#contact">{ICON_MAIL}Contact me</a>')
    out = head(f'{P_["name"]} · Marketer & Copywriter',
               "Azwad Sifat: marketer and copywriter trained in paid media, direct-response copy, email, funnels, sales, e-commerce and no-code. One page per role.",
               root, BASE)
    out += hero(["Marketer & Copywriter"], pitch, ctas)
    out += "<main>\n"
    out += sec("bring", "What I bring", "Trained across the whole funnel", bring_block(D.HOME_BRING))
    out += sec("roles", "Roles", "What are you hiring for?",
               '<div class="picker">' + "".join(role_pick(r, root) for r in D.ROLES) + "</div>",
               "Each page leads with the skills, methods and training that matter for that role.")
    about = '''<p class="bio">I work both sides of growth. As a copywriter I write the <b>hooks, angles and scripts</b>. As a performance marketer I read the numbers (<b>CPA, ROAS, CAC/LTV and cohort retention</b>) to decide what to scale, fix or cut.</p>'''
    out += sec("about", "About", "I write the ads and read the numbers", about)
    out += sec("training", "Professional training", "Seven programs, one skill set", training_block(D.TRAINING), TRAIN_P)
    out += sec("skills", "Skills &amp; tools", "Channels, tools and certifications", skills_block(D.HOME_SKILLS, D.TOOLS_ALL))
    out += contact_block("I'm open to remote marketing, copywriting, sales, e-commerce and no-code roles, in any time zone.",
                         "Marketer &amp; Copywriter")
    out += "</main>\n"
    out += dock(f'<a class="dock-cv" href="mailto:{EMAIL}">{ICON_MAIL}Email</a>',
                [("roles", "Roles"), ("about", "About"), ("training", "Training"), ("contact", "Contact")])
    out += tail(root)
    return out


def why_tile(w):
    return f'<article class="tile"><p>{e(w)}</p></article>'


def training_tile(k):
    meta, title, topics = D.TRAINING[k]
    return (f'<article class="tile funnel"><span class="eyebrow">{e(meta)}</span><h4>{e(title)}</h4>'
            f'<dl class="kv"><dt>Covers</dt><dd>{e(topics)}</dd></dl></article>')


def role_page(r):
    root = "../../"
    parts = [p.strip() for p in r["title"].split("·")]
    ctas = (f'<a class="btn primary" href="#contact">Contact me</a>'
            f'<a class="btn" href="{WA}" target="_blank" rel="noopener">{ICON_WA}WhatsApp</a>')
    out = head(f'{P_["name"]} · {r["role"]}', r["summary"], root, f"{BASE}roles/{slug(r)}/", num(r))
    out += hero(parts, e(r["summary"]), ctas)
    out += "<main>\n"
    bio = "".join(f'<p class="bio">{e(p)}</p>' for p in r["bio"])
    about = f'''<div class="about-grid">
  <div class="bio-col">{bio}</div>
  {capabilities_card(r["groups"])}
</div>
<h3 class="sub-h">Why I fit this role</h3>
<div class="funnels">{"".join(why_tile(w) for w in r["why"])}</div>'''
    out += sec("bring", "What I bring", "What you get for this role", bring_block(r["bring"]), e(r["sub"]))
    out += sec("about", "About", e(r["role"]), about)
    out += sec("methods", "Methods", "Methods and frameworks I use", methods_block(r["methods"]))
    out += sec("training", "Professional training", "Programs behind this role", training_block(r["training"]), TRAIN_P)
    out += sec("skills", "Skills &amp; tools", "Skills, tools and certifications", skills_block(r["skills"], r["tools"]))
    others = "".join(f'<a class="chip-link" style="--acc:{THEMES[num(o)][1]}" href="{root}roles/{slug(o)}/"><span>{num(o)}</span>{e(o["role"])}</a>'
                     for o in D.ROLES if o is not r)
    extra = f'<div class="others"><h3 class="sub-h">Hiring for something else?</h3><div class="others-list"><a class="chip-link home" href="{root}">All roles</a>{others}</div></div>'
    out += contact_block(f"I'm open to remote {e(r['role'])} roles, in any time zone.", e(r["title"]), extra)
    out += "</main>\n"
    out += dock(f'<a class="dock-cv" href="{root}">{ICON_BACK}All roles</a>',
                [("about", "About"), ("methods", "Methods"), ("training", "Training"), ("contact", "Contact")])
    out += tail(root)
    return out


EXTRA_CSS = r"""
/* ---------- additions for the multi-role site (same tokens as above) ---------- */
.results.six { grid-template-columns: repeat(3, minmax(0, 1fr)); }
@media (max-width: 960px) { .results.six { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 520px) { .results.six { grid-template-columns: 1fr; } }
.work.two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
@media (max-width: 640px) { .work.two { grid-template-columns: 1fr; } }
.row dd a { color: var(--ink); }

.hero { background: radial-gradient(60% 50% at 50% 22%, rgba(var(--glow-rgb), .10), transparent 70%); }
.kpi .num { text-shadow: 0 0 28px rgba(var(--mint-rgb), .18); }

/* role picker */
.picker { display: grid; gap: 14px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
@media (max-width: 760px) { .picker { grid-template-columns: 1fr; } }
.pick { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 16px; align-items: start; text-decoration: none; transition: border-color .25s, transform .25s, background .25s; }
.pick:hover { border-color: color-mix(in srgb, var(--acc, var(--mint)) 45%, var(--line-2)); background: linear-gradient(180deg, color-mix(in srgb, var(--acc, var(--mint)) 8%, transparent), transparent 55%), var(--panel); }
@media (prefers-reduced-motion: no-preference) { .pick:hover { transform: translateY(-2px); } }
.pick-n { font-family: var(--font-mono); font-size: 13px; color: var(--acc, var(--mint)); padding-top: 3px; }
.pick-n::before { content: ""; display: block; width: 10px; height: 10px; border-radius: 3px; margin-bottom: 8px; background: var(--acc, var(--mint)); box-shadow: 0 0 14px var(--acc, var(--mint)); }
.pick-body { display: grid; gap: 6px; min-width: 0; }
.pick h3 { font-size: 19px; font-weight: 600; line-height: 1.3; }
.pick-sub { font-size: 14px; color: var(--muted); }
.pick-proof { margin-top: 6px; font-size: 14px; color: var(--ink-2); }
.pick-proof b { font-family: var(--font-mono); font-weight: 500; color: var(--acc, var(--mint)); margin-right: 4px; }
.pick-go { font-size: 20px; color: var(--muted); transition: color .2s, transform .2s; }
.pick:hover .pick-go { color: var(--acc, var(--mint)); transform: translateX(3px); }

/* role page */
.bio-col { display: grid; gap: 18px; }
h4.grp { margin: 22px 0 0; font-family: var(--font-mono); font-size: 12px; font-weight: 500; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); }
h4.grp + ul.ticks { margin-top: 10px; }
.fit h4 b { font-weight: 600; }
.funnel .eyebrow { font-size: 11px; color: var(--muted); }
.edge p { font-size: 15px; margin-top: 10px; }
.edge h4 { margin-top: 10px; }
@media (min-width: 861px) { .span2 { grid-column: span 2; } .span3 { grid-column: 1 / -1; } }
.bring .num { font-size: clamp(26px, 2.7vw, 34px); color: var(--mint); }
.methods { display: grid; gap: 14px; grid-template-columns: repeat(6, minmax(0, 1fr)); }
.methods .tile { grid-column: span 2; }
.methods .tile:nth-child(n+4) { grid-column: span 3; }
.methods h3 { font-size: 17px; font-weight: 600; }
.methods p { font-size: 15px; margin-top: 8px; color: var(--ink-2); }
@media (max-width: 860px) { .methods, .methods .tile, .methods .tile:nth-child(n+4) { grid-template-columns: 1fr; grid-column: auto; } }
.others { margin-top: 24px; }
.others .sub-h { margin-top: 56px; }
.others-list { display: flex; flex-wrap: wrap; gap: 8px; }
.chip-link { display: inline-flex; align-items: center; gap: 8px; font-size: 14px; color: var(--ink-2); text-decoration: none; border: 1px solid var(--line-2); border-radius: 999px; padding: 7px 14px; background: var(--panel); transition: border-color .2s, color .2s; }
.chip-link span { font-family: var(--font-mono); font-size: 12px; color: var(--acc, var(--mint)); }
.chip-link:hover { border-color: var(--acc, var(--muted)); }
.chip-link:hover { color: var(--ink); }
.chip-link.home { border-color: var(--mint); color: var(--ink); }
"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#06080c"/><circle cx="32" cy="32" r="15" fill="none" stroke="#bfd6ff" stroke-width="3" stroke-dasharray="2 4"/><ellipse cx="32" cy="34" rx="25" ry="7" fill="none" stroke="#bfd6ff" stroke-opacity=".5" stroke-width="1.5" transform="rotate(-17 32 34)"/><rect x="50" y="22" width="6" height="6" fill="#5eead4"/></svg>'


def build():
    css = open(os.path.join(HERE, "ref.css")).read()
    for a, b in [("color: #04110f;", "color: #07090d;"), ("background: #7ff0de;", "filter: brightness(1.1);"),
                 ("rgba(191, 214, 255, .035)", "rgba(var(--ice-rgb), .035)")]:
        assert a in css, a; css = css.replace(a, b)
    css = css + EXTRA_CSS + "\n:root{padding-top:env(safe-area-inset-top,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}\n"
    js = open(os.path.join(HERE, "ref.js")).read()
    old = "['results', 'work', 'about', 'skills', 'contact'].forEach((id) => { const el = document.getElementById(id); if (el) spy.observe(el); });"
    assert old in js
    for a, b in [("'#d6e2ff'", "STAR"), ("'rgba(191,214,255,.32)'", "`rgba(${ICE},.32)`"),
                 ("'rgba(94,234,212,.25)'", "`rgba(${ACC},.25)`"), ("'#5eead4'", "`rgb(${ACC})`"),
                 ("'rgba(120,160,255,.16)'", "`rgba(${GLOW},.2)`"), ("'rgba(120,160,255,0)'", "`rgba(${GLOW},0)`"),
                 ("L.fillStyle = '#bfd6ff';", "L.fillStyle = `rgb(${ICE})`;"), ("'rgba(191,214,255,.28)'", "`rgba(${ICE},.28)`")]:
        assert a in js, a; js = js.replace(a, b)
    hook = "const BG = getComputedStyle(document.documentElement).getPropertyValue('--night').trim() || '#06080c';"
    assert hook in js
    js = js.replace(hook, hook + """
  const CS = getComputedStyle(document.documentElement), cv = (n, d) => CS.getPropertyValue(n).trim() || d;
  const ACC = cv('--mint-rgb', '94,234,212'), ICE = cv('--ice-rgb', '191,214,255'), GLOW = cv('--glow-rgb', '120,160,255');
  const STAR = `rgb(${ICE.split(',').map((v) => Math.round(+v + (255 - v) * .35)).join(',')})`;""")
    js = js.replace(old, "document.querySelectorAll('main section[id]').forEach((el) => spy.observe(el));")
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    open(os.path.join(OUT, "assets", "site.css"), "w").write(css)
    open(os.path.join(OUT, "assets", "site.js"), "w").write(js)
    open(os.path.join(OUT, "assets", "favicon.svg"), "w").write(FAVICON)
    open(os.path.join(OUT, "index.html"), "w").write(home())
    for r in D.ROLES:
        d = os.path.join(OUT, "roles", slug(r))
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(role_page(r))
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print("built", OUT)


if __name__ == "__main__":
    build()
