# -*- coding: utf-8 -*-
"""Static generator for github.io/Portfolio — same design as the original single page,
now with one page per role. Content comes from /home/user/cv/data.py (reference-CV facts only)."""
import html, os, re, shutil, sys
sys.path.insert(0, "/home/user/cv")
import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "out")
P_ = D.PERSON
EMAIL = P_["email"]
PHONE = P_["phones"][0]
PHONE_RAW = "+8801895639106"
WA = "https://wa.me/8801895639106"
LI = "https://www.linkedin.com/in/azwad-sifat-24986b451/"
LI_TXT = P_["linkedin"]


def e(t):
    return html.escape(t, quote=True)


def rich(t):
    """escape, but keep <b>…</b>"""
    return e(t).replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")


def slug(r):
    return r["slug"].split("_", 1)[1].lower().replace("_", "-")


def num(r):
    return r["slug"][:2]


# ---------------------------------------------------------------- icons
ICON_DOC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/></svg>'
ICON_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
ICON_LI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></svg>'
ICON_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l1.7-4.6A8.5 8.5 0 1 1 8 19.6z"/><path d="M9 9.5c.3 2.2 2.3 4.3 4.6 4.8l1.2-1.2 1.7.8-.4 1.6c-3.4.4-7.4-3.3-7.4-7.1l1.6-.4.8 1.7z"/></svg>'
ICON_BACK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg>'

# ---------------------------------------------------------------- mini charts (to scale, as on the original)


def bars(rows, head=None, big=None):
    out = ['<div class="cmp">']
    if head:
        out.append(f'<div class="cmp-head"><span>{e(head)}</span><b>{e(big or "")}</b></div>')
    for label, w, val, now in rows:
        out.append(f'<div class="bar{" now" if now else ""}"><span>{e(label)}</span><span class="track" aria-hidden="true"><i style="width:{w}%"></i></span><span class="val">{e(val)}</span></div>')
    out.append("</div>")
    return "".join(out)


def chips(items):
    return "".join(f'<span class="chip">{e(i)}</span>' for i in items)


KPI_VIZ = {
    "spend": f'<div class="viz chips">{chips(["Meta", "TikTok", "Google"])}</div>',
    "rev": '<div class="viz">' + bars([("Start", 2.9, "$200K", 0), ("Now", 100, "$7M+", 1)]) + "</div>",
    "roas": '<div class="viz">' + bars([("Spend", 25, "$250K", 0), ("Revenue", 100, "$1M+", 1)]) + "</div>",
    "cac": '<div class="viz">' + bars([("Before", 100, "100", 0), ("After", 75, "75", 1)]) + "</div>",
    "cvr": '<div class="viz">' + bars([("Before", 76.9, "100", 0), ("After", 100, "130", 1)]) + "</div>",
    "tiktok": '<div class="viz"><div class="cmp"><div class="cmp-head"><span>Share of revenue at launch</span><b>15%</b></div><div class="share" aria-hidden="true"><i style="width:15%"></i></div></div></div>',
    "deal": '<div class="viz">' + bars([("Before", 65.8, "2.5x", 0), ("After", 100, "3.8x", 1)]) + "</div>",
    "demos": '<div class="viz">' + bars([("Before", 71.4, "100", 0), ("After", 100, "140", 1)]) + "</div>",
    "errors": '<div class="viz">' + bars([("Before", 100, "100", 0), ("After", 10, "10", 1)]) + "</div>",
    "blog": '<div class="viz">' + bars([("Before", 10, "100", 0), ("After", 100, "1,000", 1)]) + "</div>",
    "hours": f'<div class="viz chips">{chips(["HubSpot", "Zapier", "Calendly"])}</div>',
}


def kpi(key):
    v, label, note = D.M[key]
    label = label[0].upper() + label[1:]
    note = note[0].upper() + note[1:]
    return (f'<article class="tile kpi"><div class="num">{e(v)}</div><div class="what">{e(label)}</div>'
            f'<div class="sub">{e(note)}</div>{KPI_VIZ[key]}</article>')


SQUARES = '<div class="squares" aria-hidden="true">' + '<i class="start"></i>' * 2 + "<i></i>" * 8 + '</div><div class="legend"><span class="start">at start</span><span>added</span></div>'

CASES = {
    "ab": ("Creative testing", "Meta Ads A/B testing framework", "A repeatable test loop across creatives, audiences and placements.",
           bars([("Before", 100, "", 0), ("After", 75, "", 1)], "Customer acquisition cost", "−25%")
           + bars([("Before", 76.9, "", 0), ("After", 100, "", 1)], "Conversion rate", "+30%")),
    "tiktok": ("New channel launch", "TikTok Ads, from $0 to $50K a month", "Opened TikTok as a new paid channel and scaled it to $50K in monthly revenue.",
               '<div class="cmp"><div class="cmp-head"><span>Share of revenue at launch</span><b>15%</b></div><div class="share" aria-hidden="true"><i style="width:15%"></i></div></div>'
               + bars([("Insta", 100, "", 0), ("TikTok", 70, "", 1)], "CAC vs Instagram", "−30%")),
    "deal": ("Media deals", "Google Ads bulk-buy negotiation", "Negotiated better terms on a bulk media buy with the Google Ads team.",
             bars([("Before", 65.8, "2.5x", 0), ("After", 100, "3.8x", 1)], "ROAS", "2.5x → 3.8x")
             + bars([("Before", 100, "", 0), ("After", 85, "", 1)], "Cost per click", "−15%")),
    "funnel": ("Sales-led funnel", "Lead nurturing workflow", "Automated follow-up for the sales-led demo funnel, with demos tracked to closed-won revenue in the CRM.",
               bars([("Before", 71.4, "", 0), ("After", 100, "", 1)], "Demo bookings", "+40%")
               + '<div class="cmp"><div class="cmp-head"><span>Team time saved</span><b>10+ hrs/week</b></div></div>'),
    "playbook": ("SOPs &amp; playbooks", "Paid Ads Team Playbook", "Documented how the team sets up and launches every campaign.",
                 bars([("Before", 100, "", 0), ("After", 10, "", 1)], "Campaign setup errors", "−90%")
                 + '<div class="cmp"><div class="cmp-head"><span>New-hire onboarding</span><b>3 days</b></div></div>'),
    "content": ("Content &amp; SEO", "Content team scale-up", "Grew the content and SEO team to build top-of-funnel demand. Output rose 300%.",
                '<div class="cmp"><div class="cmp-head"><span>Writers</span><b>2 → 10</b></div>' + SQUARES + "</div>"
                + bars([("Before", 10, "", 0), ("After", 100, "", 1)], "Blog traffic", "+900%")),
}


def case(key):
    tag, title, desc, viz = CASES[key]
    tools = D.P[key][3]
    return (f'<article class="tile case"><span class="eyebrow">{tag}</span><h3>{e(title)}</h3>'
            f'<p class="desc">{e(desc)}</p><div class="viz">{viz}</div><p class="tools">{e(tools)}</p></article>')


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
<link rel="stylesheet" href="{root}assets/site.css">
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
    return f'<script src="{root}assets/site.js" defer></script>\n</body>\n</html>\n'


def job_card(groups=None, simple=None):
    j = D.JOB
    top = (f'<div class="role-top"><h3>{e(j["title"])}</h3><span class="when">{e(j["dates"])}</span></div>'
           f'<p class="role-org">{e(j["company"])} <span>· {e(j["where"])}</span></p>'
           f'<div class="chips">{chips(["Gemini AI subscriptions", "YouTube Premium", "YouTube ads"])}</div>')
    if simple:
        body = '<ul class="ticks">' + "".join(f"<li>{rich(x)}</li>" for x in simple) + "</ul>"
    else:
        body = "".join(f'<h4 class="grp">{e(t)}</h4><ul class="ticks">' + "".join(f"<li>{rich(D.B[k])}</li>" for k in ks) + "</ul>"
                       for t, ks in groups)
    return f'<article class="tile role">{top}{body}</article>'


def skills_block(core, extra_left=""):
    tools = "".join(f'<div><h3>{e(g)}</h3><div class="chips">{chips(ts)}</div></div>' for g, ts in D.TOOLS_ALL.items())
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
    v, label, _ = D.M[r["metrics_cv"][0]]
    return (f'<a class="tile pick" style="--acc:{THEMES[num(r)][1]}" href="{root}roles/{slug(r)}/">'
            f'<span class="pick-n">{num(r)}</span>'
            f'<span class="pick-body"><h3>{e(r["role"])}</h3><span class="pick-sub">{e(r["sub"].replace("  |  ", " · "))}</span>'
            f'<span class="pick-proof"><b>{e(v)}</b> {e(label)}</span></span>'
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
    pitch = ("I write the ads and buy the media. At Google I manage <b>$5M a year</b> in paid media across Meta, TikTok and Google, "
             "and grew annual revenue from $200K to <b>over $7M</b>. Pick the role you're hiring for and see the proof that matters to it.")
    ctas = ('<a class="btn primary" href="#roles">See roles</a>'
            f'<a class="btn" href="#contact">{ICON_MAIL}Contact me</a>')
    out = head(f'{P_["name"]} · Marketer & Copywriter',
               "Azwad Sifat: marketer and copywriter at Google. $5M a year in paid media, annual revenue grown from $200K to $7M+. One page per role.",
               root, BASE)
    out += hero(["Marketer & Copywriter", "Google"], pitch, ctas)
    out += "<main>\n"
    out += sec("results", "Results", "What I've delivered at Google",
               '<div class="results">' + "".join(kpi(k) for k in ["spend", "rev", "roas", "cac"]) + "</div>")
    out += sec("roles", "Roles", "What are you hiring for?",
               '<div class="picker">' + "".join(role_pick(r, root) for r in D.ROLES) + "</div>",
               "Each page leads with the numbers, projects and training that matter for that role. Same facts, same job, different emphasis.")
    out += sec("work", "Selected work", "Six projects, measured before and after",
               '<div class="work">' + "".join(case(k) for k in ["ab", "tiktok", "deal", "funnel", "playbook", "content"]) + "</div>",
               'Bars are drawn to scale. Where a project changed a rate, "before" is set to 100.')
    about = f'''<div class="about-grid">
  <p class="bio">I work both sides of growth. As a copywriter I write the <b>hooks, angles and scripts</b>. As a performance marketer I read the numbers (<b>CPA, ROAS, CAC/LTV and cohort retention</b>) to decide what to scale, fix or cut. I've launched channels from zero, negotiated media deals, and built the playbooks and automations that help a team scale.</p>
  {job_card(simple=[D.B["spend"], D.B["analytics"], D.B["copy"]])}
</div>
<h3 class="sub-h">How I measure each funnel</h3>
<p class="sub-p">Each funnel is judged on its own metric, so pipeline and content numbers never get mixed into subscription results.</p>
<div class="funnels">
  <article class="tile funnel"><h4>Self-serve subscriptions</h4><dl class="kv"><dt>Channels</dt><dd>Meta, TikTok, Google</dd></dl><dl class="kv"><dt>Judged on</dt><dd>Subscriptions, CAC and ROAS</dd></dl><dl class="kv"><dt>Result</dt><dd class="res">$7M+ annual revenue</dd></dl></article>
  <article class="tile funnel"><h4>Sales-led demos</h4><dl class="kv"><dt>Tools</dt><dd>HubSpot, Zapier, Calendly</dd></dl><dl class="kv"><dt>Judged on</dt><dd>Pipeline tied to closed-won revenue</dd></dl><dl class="kv"><dt>Result</dt><dd class="res">Demo bookings +40%</dd></dl></article>
  <article class="tile funnel"><h4>Content &amp; SEO</h4><dl class="kv"><dt>Tools</dt><dd>Ahrefs, Trello, Grammarly</dd></dl><dl class="kv"><dt>Judged on</dt><dd>Blog-to-conversion rate: sign-ups, trials, demos</dd></dl><dl class="kv"><dt>Result</dt><dd class="res">Blog traffic +900%</dd></dl></article>
</div>
<h3 class="sub-h">What I bring to a growth team</h3>
<div class="fit">
  <article class="tile"><h4>AI subscription experience</h4><p>I've acquired paying users for Gemini AI subscriptions and YouTube Premium.</p></article>
  <article class="tile"><h4>Spend at scale</h4><p>$5M a year, $400K+ a month, with full ownership of results.</p></article>
  <article class="tile"><h4>New channels from zero</h4><p>Took TikTok to 15% of revenue at launch, with a CAC 30% below Instagram.</p></article>
  <article class="tile"><h4>Copy and numbers in one hire</h4><p>I write the creative the budget is buying, then judge it on CAC and ROAS.</p></article>
</div>'''
    out += sec("about", "About", "I write the ads and read the numbers", about)
    core = ["Paid acquisition & UA", "Campaign scaling", "Creative testing", "Creative briefs & copywriting", "CPA, ROAS, CAC/LTV",
            "Cohort & retention analysis", "Landing page & funnel CRO", "Media buying & negotiation", "Automation & SOPs", "Subscription growth"]
    out += sec("skills", "Skills &amp; tools", "Channels, tools and certifications", skills_block(core))
    out += contact_block("I'm open to remote marketing, copywriting and growth roles, in any time zone.",
                         "Marketer &amp; Copywriter · Google")
    out += "</main>\n"
    out += dock(f'<a class="dock-cv" href="mailto:{EMAIL}">{ICON_MAIL}Email</a>',
                [("roles", "Roles"), ("work", "Work"), ("about", "About"), ("contact", "Contact")])
    out += tail(root)
    return out


def why_tile(w):
    m = re.match(r"<b>(.*?):?</b>:?\s*(.*)", w)
    t, rest = (m.group(1).rstrip(":"), m.group(2)) if m else ("", w)
    rest = rest[0].upper() + rest[1:] if rest else rest
    return f'<article class="tile"><h4>{rich(t)}</h4><p>{rich(rest)}</p></article>'


def training_tile(k):
    title, meta, topics = D.T[k]
    return (f'<article class="tile funnel"><span class="eyebrow">{e(meta)}</span><h4>{e(title)}</h4>'
            f'<dl class="kv"><dt>Covers</dt><dd>{e(topics)}</dd></dl></article>')


def role_page(r):
    root = "../../"
    parts = [p.strip() for p in r["title"].split("·")]
    ctas = (f'<a class="btn primary" href="#contact">Contact me</a>'
            f'<a class="btn" href="{WA}" target="_blank" rel="noopener">{ICON_WA}WhatsApp</a>')
    out = head(f'{P_["name"]} · {r["role"]}', re.sub("<.*?>", "", r["summary_r"]), root, f"{BASE}roles/{slug(r)}/", num(r))
    out += hero(parts, rich(r["summary_r"]), ctas)
    out += "<main>\n"
    out += sec("results", "Results", "The numbers that matter for this role",
               '<div class="results six">' + "".join(kpi(k) for k in r["metrics_cv"]) + "</div>",
               e(r["sub"].replace("  |  ", " · ")))
    n = len(r["projects"])
    out += sec("work", "Selected work", f'{["Zero","One","Two","Three","Four","Five","Six"][n]} projects, measured before and after',
               '<div class="work two">' + "".join(case(k) for k in r["projects"]) + "</div>",
               'Bars are drawn to scale. Where a project changed a rate, "before" is set to 100.')
    bio = "".join(f'<p class="bio">{rich(p)}</p>' for p in r["summary_cv"])
    edge = (f'<article class="tile edge"><span class="eyebrow">Analytical edge</span>'
            f'<p>{e(D.TRADING)}</p></article>')
    about = f'''<div class="about-grid">
  <div class="bio-col">{bio}</div>
  {job_card(groups=r["groups"])}
</div>
<h3 class="sub-h">Why I fit this role</h3>
<div class="fit">{"".join(why_tile(w) for w in r["why"])}</div>
<h3 class="sub-h">Professional training</h3>
<p class="sub-p">Structured programs I've completed alongside the day job, picked for this role.</p>
<div class="funnels">{"".join(training_tile(k) for k in r["training"])}{edge}</div>'''
    out += sec("about", "About", e(r["role"]), about)
    out += sec("skills", "Skills &amp; tools", "Skills, tools and certifications", skills_block(r["skills"]))
    others = "".join(f'<a class="chip-link" style="--acc:{THEMES[num(o)][1]}" href="{root}roles/{slug(o)}/"><span>{num(o)}</span>{e(o["role"])}</a>'
                     for o in D.ROLES if o is not r)
    extra = f'<div class="others"><h3 class="sub-h">Hiring for something else?</h3><div class="others-list"><a class="chip-link home" href="{root}">All roles</a>{others}</div></div>'
    out += contact_block(f"I'm open to remote {e(r['role'])} roles, in any time zone.", e(r["title"]), extra)
    out += "</main>\n"
    out += dock(f'<a class="dock-cv" href="{root}">{ICON_BACK}All roles</a>',
                [("work", "Work"), ("about", "About"), ("skills", "Skills"), ("contact", "Contact")])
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
