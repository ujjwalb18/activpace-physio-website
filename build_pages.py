"""Generates the static HTML pages for the ActivPace site (shared header/footer)."""
import hashlib
import pathlib

OUT = pathlib.Path(__file__).parent  # run: python3 build_pages.py


def _site_version():
    h = hashlib.md5()
    files = [OUT / "build_pages.py"] + sorted((OUT / "assets").rglob("*")) + sorted((OUT / "media").rglob("*"))
    for f in files:
        if f.is_file():
            h.update(f.name.encode()); h.update(f.read_bytes())
    return h.hexdigest()[:10]


SITE_VERSION = _site_version()

# Runs first on every page: if a newer version of the site has been published,
# reload once with a fresh address so the browser can't show an old cached copy.
FRESH_JS = ("<script>(function(){var V='" + SITE_VERSION + "';try{var u=new URL(location.href);"
            "if(u.searchParams.has('fresh')){u.searchParams.delete('fresh');history.replaceState(null,'',u.pathname+u.search+u.hash);}"
            "fetch('version.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.json()}).then(function(d){"
            "if(!d.v||d.v===V)return;var k='ap-fresh-'+d.v;try{if(sessionStorage.getItem(k))return;sessionStorage.setItem(k,'1');}catch(e){}"
            "var n=new URL(location.href);n.searchParams.set('fresh',d.v);location.replace(n.toString());}).catch(function(){});}catch(e){}})();</script>")
LOGO = "assets/img/logo.png"
LOGO_WHITE = "assets/img/logo-white.png"
DOMAIN = "https://activpacephysio.com.au"

I = {
 "plan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 4h6M9 2h6v4H9z"/><rect x="5" y="4" width="14" height="18" rx="2"/><path d="M9 12l2 2 4-4M9 18h6"/></svg>',
 "hands": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/></svg>',
 "team": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14.5a5 5 0 0 1 5.5 5"/></svg>',
 "clinic": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 21h18M5 21V8l7-5 7 5v13"/><path d="M12 10v6M9 13h6"/></svg>',
 "growth": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/></svg>',
 "card": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></svg>',
 "fax": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
}

NAV = [("index.html", "Home"), ("about.html", "About Us"), ("services.html", "Services"),
       ("sauna.html", "Infrared Sauna"), ("gallery.html", "Gallery"), ("contact.html", "Contact Us")]


# Services: shown in the Services dropdown, on services.html and as their own pages.
# (page file, name, one-line summary)
SERVICES = [
    ("service-physiotherapy-consultation.html", "Physiotherapy Consultation",
     "A thorough assessment, a clear explanation of what's going on, and a treatment plan built around your goals."),
    ("service-manual-therapy.html", "Manual Therapy",
     "Hands-on techniques, including Maitland and Mulligan approaches, to ease pain and restore movement."),
    ("service-advanced-dry-needling.html", "Advanced Dry Needling",
     "Trigger point and advanced neuromuscular dry needling to release muscle tension, used alongside exercise and hands-on care."),
    ("service-exercise-consultation.html", "Exercise Consultation",
     "A personalised, progressive exercise program to build strength, mobility, balance and confidence."),
    ("service-glad-exercise-program.html", "GLA:D Exercise Program",
     "An evidence-informed education and exercise program for people living with hip or knee osteoarthritis."),
    ("service-group-exercise-session.html", "Group Exercise Session",
     "Supportive, structured group classes to help you stay active, move better and stay consistent."),
]
CHEVRON = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'


def head(title, desc, path):
    return f'''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
{FRESH_JS}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{DOMAIN}/{'' if path == 'index.html' else path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://i.vimeocdn.com/video/2119173450-f0686246349c2e0b58fa21da46d09c11f8756cf63c6e52fab0639091ffc2493d-d_1280x720">
<meta name="theme-color" content="#7d46a6">
<link rel="icon" href="assets/img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&family=Fraunces:opsz,wght@9..144,500;9..144,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Physiotherapy","name":"ActivPace Physiotherapy","url":"{DOMAIN}","telephone":"+61 8 7082 3633","email":"reception@activpacephysio.com.au","address":{{"@type":"PostalAddress","streetAddress":"182 Glynburn Road","addressLocality":"Tranmere","addressRegion":"SA","postalCode":"5073","addressCountry":"AU"}},"openingHours":["Mo-Th 09:00-19:00","Fr-Sa 10:00-15:00"],"sameAs":["https://www.instagram.com/activpacephysiotherapy"]}}
</script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
'''


def header(active):
    if active.startswith("service-"):
        active = "services.html"
    items = []
    for h, t in NAV:
        cur = ' aria-current="page"' if h == active else ""
        if h == "services.html":
            sub = "".join(f'<li><a href="{f}">{n}</a></li>' for f, n, _ in SERVICES)
            items.append(f'''<div class="nav-item has-dd">
        <a href="services.html"{cur}>Services</a>
        <button class="dd-toggle" type="button" aria-expanded="false" aria-controls="dd-services" aria-label="Show services">{CHEVRON}</button>
        <ul class="dd" id="dd-services">{sub}<li class="dd-all"><a href="services.html">All services →</a></li></ul>
      </div>''')
        else:
            items.append(f'<a href="{h}"{cur}>{t}</a>')
    links = "\n      ".join(items)
    return f'''<div class="topbar">
  <div class="container">
    <span>All health funds accepted · No referral needed</span>
    <span><a data-phone href="tel:0870823633">08 7082 3633</a> · 182 Glynburn Rd, Tranmere</span>
  </div>
</div>
<header class="site-header">
  <div class="container">
    <a class="logo" href="index.html" aria-label="ActivPace Physiotherapy home">
      <img src="{LOGO}" alt="ActivPace Physiotherapy" width="752" height="200">
    </a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav"><span></span><span></span><span></span></button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <a class="btn btn-primary" data-book href="#">Book online</a>
    </nav>
  </div>
</header>
<main id="main">
'''


# Clinic opening hours (from the Google Business listing). Edit here, then rebuild.
# (day, hours text, open "HH:MM" 24h or None, close "HH:MM")
HOURS = [
    ("Monday", "9:00 am – 7:00 pm", "09:00", "19:00"),
    ("Tuesday", "9:00 am – 7:00 pm", "09:00", "19:00"),
    ("Wednesday", "9:00 am – 7:00 pm", "09:00", "19:00"),
    ("Thursday", "9:00 am – 7:00 pm", "09:00", "19:00"),
    ("Friday", "10:00 am – 3:00 pm", "10:00", "15:00"),
    ("Saturday", "10:00 am – 3:00 pm", "10:00", "15:00"),
    ("Sunday", "Closed", None, None),
]


def hours_list(cls):
    rows = "".join(
        f'<li data-day="{i}" data-open="{o or ""}" data-close="{c or ""}"><span>{d}</span><span>{t}</span></li>'
        for i, (d, t, o, c) in enumerate(HOURS))
    return f'<ul class="hours {cls}">{rows}</ul><p class="open-now" aria-live="polite"></p>'


FOOT = f'''</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="logo logo-footer" href="index.html" aria-label="ActivPace Physiotherapy home">
          <img src="{LOGO_WHITE}" alt="ActivPace Physiotherapy" width="752" height="200" loading="lazy">
        </a>
        <p style="margin-top:1rem">Personalised physiotherapy, hands-on treatment and guided rehabilitation in Tranmere, Adelaide.</p>
        <div class="social"><a data-instagram href="#" aria-label="Instagram">{I["ig"]}</a></div>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
      </div>
      <div>
        <h4>Visit</h4>
        <ul>
          <li>182 Glynburn Road<br>Tranmere SA 5073</li>
          <li><a href="https://www.google.com/maps/dir/?api=1&amp;destination=182+Glynburn+Road+Tranmere+SA" target="_blank" rel="noopener">Get directions</a></li>
        </ul>
        <div class="footer-map">
          <iframe src="https://maps.google.com/maps?q=ActivPace%20Physiotherapy%2C%20182%20Glynburn%20Road%2C%20Tranmere%20SA%205073&amp;z=15&amp;output=embed" loading="lazy" title="Map: 182 Glynburn Road, Tranmere" referrerpolicy="no-referrer-when-downgrade"></iframe>
        </div>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a data-phone href="tel:0870823633">08 7082 3633</a></li>
          <li>Fax 08 7123 2981</li>
          <li><a data-email href="mailto:reception@activpacephysio.com.au">reception@activpacephysio.com.au</a></li>
          <li><a data-book href="#">Book online</a></li>
        </ul>
        <h4 style="margin-top:1.8rem">Opening hours</h4>
        {hours_list("hours-footer")}
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> ActivPace Physiotherapy. All rights reserved.</span>
      <span>All health funds accepted · No referral needed</span>
    </div>
  </div>
</footer>
<a class="btn btn-primary mobile-book" data-book href="#">{I["cal"].replace('<svg', '<svg width="18" height="18"')} Book an appointment</a>
<div class="cookie" role="region" aria-label="Cookie notice">
  <p>We use analytics cookies to understand how people use our website, so we can improve it. No personal details are collected.</p>
  <div class="cookie-actions">
    <button class="btn btn-primary" type="button" data-consent="yes">Accept</button>
    <button class="btn btn-outline" type="button" data-consent="no">Decline</button>
  </div>
</div>
<script src="assets/js/config.js"></script>
<script src="assets/js/main.js"></script>
'''


def bust(html):
    """Add ?v=<content hash> to local CSS/JS links so browsers load fresh files after each update."""
    for asset in ("assets/css/style.css", "assets/js/config.js", "assets/js/main.js",
                  "media/media.js", "assets/js/gallery.js"):
        v = hashlib.md5((OUT / asset).read_bytes()).hexdigest()[:8]
        html = html.replace(f'"{asset}"', f'"{asset}?v={v}"')
    return html


def page(path, title, desc, body, extra_js=""):
    html = bust(head(title, desc, path) + header(path) + body + FOOT + extra_js + "</body>\n</html>\n")
    (OUT / path).write_text(html, encoding="utf-8")


CTA = '''
<section class="section">
  <div class="container">
    <div class="cta-band reveal">
      <div>
        <h2>Ready to move better?</h2>
        <p>Book online in under a minute, or call us and we'll find a time that suits.</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-light" data-book href="#">Book an appointment</a>
        <a class="btn btn-outline-light" data-phone data-keep href="tel:0870823633">Call 08 7082 3633</a>
      </div>
    </div>
  </div>
</section>
'''

I["sun"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
I["drop"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M12 2.7s6.5 7 6.5 11.8a6.5 6.5 0 0 1-13 0C5.5 9.7 12 2.7 12 2.7z"/></svg>'
I["alert"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M10.3 3.9L1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/></svg>'
I["download"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>'
I["leaf"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M11 20A7 7 0 0 1 4 13c0-6 6-9 16-9 0 10-3 16-9 16z"/><path d="M4 20c4-4 7-6 11-8"/></svg>'

# Health funds shown on the site as round badges.
# (name, logo file in assets/img/funds/, circle colour, logo width as % of circle)
# Logos are white (or brand-adjusted) versions made to sit on the circle colour.
FUNDS = [
    ("nib", "nib.svg", "#144A38", 72),
    ("HCF", "hcf.png", "#E2004F", 70),
    ("AAMI Health Insurance", "aami.svg", "#CC0000", 66),
    ("Apia Health Insurance", "apia.svg", "#063F7B", 46),
    ("Suncorp Health Insurance", "suncorp.svg", "#004346", 80),
    ("Qantas Health Insurance", "qantas.svg", "#E40000", 80),
    ("ING Health Insurance", "ing.png", "#FF6200", 72),
    ("IMAN Australian Health Plans", "iman.svg", "#37306B", 68),
    ("GU Health", "guhealth.svg", "#3D6C89", 80),
    ("Real Health Insurance", "real.png", "#6E2A7E", 76),
    ("Australian Seniors Health Insurance", "seniors.svg", "#003767", 74),
    ("Westfund", "westfund.svg", "#F06020", 70),
    ("Medicare", "medicare.svg", "#008542", 80),
    ("DVA (Department of Veterans' Affairs)", "dva.svg", "#1F3A5F", 72),
]


def fund_tiles():
    return "\n        ".join(
        f'<li class="fund" style="--c:{c};--w:{w}%" title="{n}"><img src="assets/img/funds/{f}?v={hashlib.md5((OUT / 'assets/img/funds' / f).read_bytes()).hexdigest()[:8]}" alt="{n}" loading="lazy"></li>'
        for n, f, c, w in FUNDS)


FUNDS_BLOCK = f'''
<section class="section section-alt" id="health-funds">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Claims &amp; payments</span>
      <h2>Health funds, Medicare &amp; DVA</h2>
      <p class="lead">All health funds accepted, with on-the-spot claiming where available. We also accept Medicare* and DVA*.</p>
    </div>
    <ul class="funds reveal">
        {fund_tiles()}
    </ul>
    <p class="center funds-note"><strong>HCF More for Muscles provider.</strong> Don't see your fund? Walk in to get a free quote.<br><span class="funds-footnote">*An EPC referral is required for Medicare and DVA patients.</span></p>
  </div>
</section>
'''

GALLERY_JS = '<script src="media/media.js"></script>\n<script src="assets/js/gallery.js"></script>\n'

# ---------------------------------------------------------------- HOME
features = [
 ("plan", "Personalised Care Plans", "Everybody is different. Your plan is tailored to your symptoms, lifestyle and goals, so your rehabilitation feels realistic and measurable."),
 ("hands", "Hands-On Treatment + Guided Rehab", "We combine hands-on treatment with practical exercise rehabilitation to reduce pain, restore movement and build lasting strength."),
 ("team", "Friendly, Supportive Team", "Warm, approachable care from a team that listens to your needs and guides you step by step, so your rehab feels simple and achievable."),
 ("clinic", "Modern, Comfortable Clinic", "A welcoming clinic with private treatment areas and a calm environment to help you focus on your recovery."),
 ("growth", "Long-Term Results", "We don't just treat the problem. By addressing contributing factors and building better movement habits, we help stop it coming back."),
 ("card", "Easy Claims & Flexible Appointments", "On-the-spot health fund claiming (where available) and flexible appointment times that fit around your week."),
]
cards = "\n".join(f'''      <article class="card reveal">
        <div class="icon">{I[ic]}</div>
        <h3>{t}</h3>
        <p>{d}</p>
      </article>''' for ic, t, d in features)

page("index.html",
 "ActivPace Physiotherapy | Physio in Tranmere, Adelaide",
 "Personalised physiotherapy, hands-on treatment and guided rehabilitation at ActivPace Physiotherapy, 182 Glynburn Road, Tranmere SA. All health funds accepted, no referral needed.",
 f'''
<section class="hero">
  <div class="hero-media" aria-hidden="true">
    <iframe src="https://player.vimeo.com/video/1163108605?h=d0ebee3275&amp;background=1&amp;autoplay=1&amp;loop=1&amp;muted=1&amp;dnt=1" allow="autoplay; fullscreen" tabindex="-1" title="Background video"></iframe>
  </div>
  <div class="container">
    <span class="eyebrow">Physiotherapy in Tranmere, Adelaide</span>
    <h1>Your road to recovery starts here.</h1>
    <p>We help you move better, feel stronger and get back to what you love, with personalised physiotherapy, hands-on treatment and guided rehabilitation.</p>
    <div class="btn-row">
      <a class="btn btn-light" data-book href="#">Book an appointment</a>
      <a class="btn btn-outline-light" href="contact.html">Request a call back</a>
    </div>
    <div class="hero-badges">
      <span class="badge">All health funds accepted</span>
      <span class="badge">No referral needed</span>
      <span class="badge">On-the-spot claiming</span>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2">
    <div class="reveal">
      <span class="eyebrow">Road to recovery</span>
      <h2>Top-notch physiotherapy, right here.</h2>
      <p class="lead">At our clinic we offer hands-on treatment and guided rehabilitation, building clear plans that deliver lasting results.</p>
      <ul class="check-list">
        <li>Thorough assessment and a clear explanation of what's going on</li>
        <li>Treatment built around your goals, whether that's sport, work or everyday life</li>
        <li>Practical exercises you can keep doing between appointments</li>
      </ul>
      <div class="btn-row">
        <a class="btn btn-primary" data-book href="#">Book an appointment</a>
        <a class="btn btn-outline" href="services.html">Our services</a>
      </div>
    </div>
    <div class="media-frame reveal">
      <img src="https://img1.wsimg.com/isteam/ip/0b987574-a616-498d-b56b-0c673b8038a7/APP.jpg/:/rs=w:1200,m" alt="ActivPace Physiotherapy reception area" loading="lazy">
      <span class="tag">182 Glynburn Rd, Tranmere</span>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Why ActivPace</span>
      <h2>Physiotherapy, made personal.</h2>
    </div>
    <div class="grid grid-3">
{cards}
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2">
    <div class="profile-card reveal">
      <div class="profile-avatar"><img src="assets/img/ravi-square.jpg" alt="Ravi Kataria" width="400" height="400" loading="lazy"></div>
      <h3 style="font-size:1.7rem">Ravi Kataria</h3>
      <p class="role">Clinic Director &amp; Senior Physiotherapist</p>
      <p>With over 16 years of hands-on clinical experience, Ravi brings calm confidence, practical advice and genuine care to every appointment.</p>
      <div class="btn-row">
        <a class="btn btn-primary" data-book href="#">Book with Ravi</a>
        <a class="btn btn-outline" href="about.html">Meet Ravi</a>
      </div>
    </div>
    <div class="reveal">
      <div class="stats">
        <div class="stat"><strong>16+</strong><span>years of clinical experience</span></div>
        <div class="stat"><strong>All</strong><span>health funds accepted</span></div>
        <div class="stat"><strong>No</strong><span>referral needed</span></div>
        <div class="stat"><strong>GLA:D</strong><span>hip &amp; knee OA program</span></div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="sauna-teaser reveal">
      <div class="sauna-teaser-text">
        <span class="eyebrow">New at ActivPace</span>
        <h2>Infrared Sauna</h2>
        <p>Make time to unwind. Explore infrared sauna sessions at ActivPace Physio and add a dedicated moment of relaxation to your exercise and wellbeing routine.</p>
        <div class="btn-row"><a class="btn btn-light" href="sauna.html">More info on the Infrared Sauna →</a></div>
      </div>
      <div class="sauna-glow" aria-hidden="true"></div>
    </div>
  </div>
</section>
{FUNDS_BLOCK}
<section class="section section-sage">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Gallery</span>
      <h2>Take a look inside</h2>
      <p class="lead">Photos and videos from the clinic, our classes and the exercises we use in rehab.</p>
    </div>
    <div class="gallery-grid" data-gallery data-limit="6"></div>
    <div class="center" style="margin-top:2rem"><a class="btn btn-outline" href="gallery.html">View full gallery</a></div>
  </div>
</section>
{CTA}''', GALLERY_JS)

# ---------------------------------------------------------------- ABOUT
training = ["Trigger point dry needling", "Advanced neuromuscular dry needling", "The McKenzie Method",
            "Headache management (Dean Watson)", "Shoulder rehabilitation", "Maitland mobilisation concept",
            "The Mulligan Concept", "Hands-on manual therapy", "GLA:D exercise program"]
page("about.html",
 "About Us | Ravi Kataria, ActivPace Physiotherapy",
 "Meet Ravi Kataria, Clinic Director and Senior Physiotherapist at ActivPace Physiotherapy in Tranmere, Adelaide, with over 16 years of clinical experience.",
 f'''
<section class="page-hero hero-with-photo">
  <div class="container">
    <div>
      <span class="eyebrow">Meet our founder and director</span>
      <h1>Ravi Kataria</h1>
      <p>Clinic Director and Senior Physiotherapist at ActivPace Physiotherapy, with over 16 years of hands-on clinical experience.</p>
      <div class="btn-row"><a class="btn btn-light" data-book href="#">Book an appointment with Ravi</a></div>
    </div>
    <figure class="hero-portrait"><img src="assets/img/ravi-portrait.jpg" alt="Ravi Kataria, Clinic Director and Senior Physiotherapist" width="640" height="800"></figure>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">About Ravi</span>
      <h2>Calm confidence and genuine care.</h2>
      <p class="lead">With over 16 years of hands-on clinical experience, Ravi brings calm confidence, practical advice and genuine care to every appointment.</p>
      <p>Known for his clear communication and patient-first approach, Ravi helps people understand what is happening in their body, what needs to change, and how to move forward with confidence.</p>
    </div>
    <div class="profile-card reveal">
      <div class="profile-avatar"><img src="assets/img/ravi-square.jpg" alt="Ravi Kataria" width="400" height="400" loading="lazy"></div>
      <h3>Qualifications &amp; advanced training</h3>
      <p>Ravi holds a <strong>Master of Physiotherapy in Sports Rehabilitation</strong> and has completed advanced training in:</p>
      <ul class="check-list">{"".join(f"<li>{t}</li>" for t in training)}</ul>
      <p style="margin:0;color:var(--muted)">This allows him to combine thorough assessment, targeted treatment and progressive rehabilitation to support meaningful, lasting outcomes.</p>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">How Ravi can help</span>
      <h2>Treatment that fits you.</h2>
    </div>
    <div class="grid grid-3">
      <article class="card reveal"><div class="icon">{I["hands"]}</div><h3>Hands-on &amp; manual therapy</h3><p>Skilled assessment and hands-on treatment techniques to ease discomfort, improve movement and support recovery.</p></article>
      <article class="card reveal"><div class="icon">{I["growth"]}</div><h3>Exercise rehabilitation</h3><p>Personalised programs to build strength, mobility, balance and confidence, with clear progressions that match your goals and ability.</p></article>
      <article class="card reveal"><div class="icon">{I["team"]}</div><h3>Group exercise classes</h3><p>Supportive, structured classes that help you stay active, improve movement and build consistency in a welcoming clinic environment.</p></article>
      <article class="card reveal"><div class="icon">{I["clinic"]}</div><h3>GLA:D group classes</h3><p>Evidence-informed group sessions for people living with hip or knee osteoarthritis, focusing on education, strength, function and long-term self-management.</p></article>
      <article class="card reveal"><div class="icon">{I["plan"]}</div><h3>Education &amp; self-management</h3><p>Understand your condition, treatment options and movement strategies, plus practical steps to take between appointments.</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">How Ravi works</span>
      <h2>Simple, structured, tailored.</h2>
      <p>Ravi's approach is tailored to the person in front of him. He takes time to listen, assess carefully, and explain things in a way that feels clear and manageable.</p>
      <p>Each treatment plan is built around your goals, whether that means returning to sport, staying active at work, managing pain, improving balance or moving comfortably again.</p>
      <p>Patients often appreciate Ravi's calm, reassuring manner and his focus on practical steps they can use between appointments. His goal is to make recovery feel achievable, sustainable and empowering, not overwhelming.</p>
    </div>
    <div class="reveal">
      <span class="eyebrow">Leadership</span>
      <h2>Patient-first, evidence-based.</h2>
      <p>As Clinic Director, Ravi combines strategic leadership with a patient-first approach to physiotherapy. He is committed to creating a welcoming, empathetic and supportive experience, while ensuring every client receives the highest standard of evidence-based care.</p>
      <p>His leadership reflects the same values he brings to every consultation: careful listening, thorough assessment, honest guidance, and management plans tailored to each person's needs, functional level and recovery goals.</p>
      <p>Outside of work, Ravi enjoys recharging in nature with his family, walking his dogs, and bringing his creativity to life through carpentry projects.</p>
    </div>
  </div>
</section>
{CTA}''')

# ---------------------------------------------------------------- SERVICES
svc = "\n".join(f'''      <a class="service service-link reveal" href="{f}"><span class="num">{i:02d}</span><div><h3>{n}</h3><p>{d}</p><span class="more">Learn more →</span></div></a>'''
               for i, (f, n, d) in enumerate(SERVICES, 1))
conditions = ["Lower back pain", "Neck pain", "Headaches", "Shoulder pain", "Knee pain", "Hip pain",
              "Osteoarthritis", "Sports injuries", "Sprains &amp; strains", "Post-surgery rehab",
              "Balance &amp; falls", "Work-related injuries"]
page("services.html",
 "Physiotherapy Services | ActivPace Physiotherapy, Tranmere",
 "Explore physiotherapy services at ActivPace: manual therapy, dry needling, exercise rehabilitation, sports injuries, headaches, shoulder rehab and GLA:D classes.",
 f'''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Our services</span>
    <h1>Physiotherapy that gets you moving.</h1>
    <p>Hands-on treatment and guided rehabilitation, tailored to your symptoms, lifestyle and goals.</p>
    <div class="btn-row"><a class="btn btn-light" data-book href="#">Book an appointment</a></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr))">
{svc}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container grid grid-2">
    <div class="reveal">
      <span class="eyebrow">What we help with</span>
      <h2>Common conditions we treat</h2>
      <p class="lead">Not sure if physio is right for you? Give us a call and we'll talk it through.</p>
      <div class="btn-row"><a class="btn btn-outline" data-phone data-keep href="tel:0870823633">Call 08 7082 3633</a></div>
    </div>
    <ul class="pill-list reveal">{"".join(f"<li>{c}</li>" for c in conditions)}</ul>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Your first visit</span>
      <h2>What to expect</h2>
    </div>
    <div class="grid grid-3">
      <article class="card reveal"><div class="icon">{I["cal"]}</div><h3>1. Book online</h3><p>Choose a time that suits you. No referral needed, and all health funds are accepted.</p></article>
      <article class="card reveal"><div class="icon">{I["plan"]}</div><h3>2. Assessment</h3><p>We listen to your story, assess carefully and explain what's going on in plain language.</p></article>
      <article class="card reveal"><div class="icon">{I["growth"]}</div><h3>3. Your plan</h3><p>Hands-on treatment plus a clear, practical plan and exercises to keep you progressing.</p></article>
    </div>
  </div>
</section>
{FUNDS_BLOCK}
{CTA}''')


# ---------------------------------------------------------------- INFRARED SAUNA
SAUNA_CTA = '''
<section class="section">
  <div class="container">
    <div class="cta-band cta-warm reveal">
      <div>
        <h2>Interested in the infrared sauna?</h2>
        <p>Call us to book your session at ActivPace Physio, 182 Glynburn Road, Tranmere.</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-light" data-phone data-keep href="tel:0870823633">Call 08 7082 3633 to book →</a>
      </div>
    </div>
  </div>
</section>
'''

page("sauna.html",
 "Infrared Sauna | ActivPace Physiotherapy, Tranmere",
 "Infrared sauna sessions at ActivPace Physio in Tranmere, Adelaide. A dedicated space to slow down and relax alongside your exercise and wellbeing routine. Call 08 7082 3633 to book.",
 f'''
<section class="page-hero sauna-hero">
  <div class="container">
    <span class="eyebrow">Infrared Sauna</span>
    <h1>Make time to unwind.</h1>
    <p>Whether you're keeping active, working towards your fitness goals or simply looking for a moment to yourself, our infrared sauna offers a dedicated space to slow down and relax.</p>
    <div class="btn-row">
      <a class="btn btn-light" data-phone data-keep href="tel:0870823633">Call 08 7082 3633 to book</a>
      <a class="btn btn-outline-light" href="#how-it-works">How it works</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2">
    <div class="reveal">
      <span class="eyebrow">Your wellbeing, your way</span>
      <h2>Another way to look after yourself.</h2>
      <p class="lead">At ActivPace Physio, we believe looking after yourself is about finding an approach that fits your individual needs.</p>
      <p>Our infrared sauna offers another way to build relaxation into your exercise and wellbeing routine, alongside appropriate movement, rest and recovery.</p>
    </div>
    <div class="sauna-visual reveal" aria-hidden="true">
      <div class="sauna-rays"></div>
      <span class="tag">Infrared sauna · Tranmere</span>
    </div>
  </div>
</section>

<section class="section section-alt" id="how-it-works">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">The basics</span>
      <h2>How does an infrared sauna work?</h2>
      <p class="lead">Infrared saunas use infrared emitters to warm your body directly, rather than heating the air around you like a traditional sauna heater.</p>
    </div>
    <div class="grid grid-3">
      <article class="card reveal"><div class="icon">{I["sun"]}</div><h3>Direct, gentle heat</h3><p>Infrared emitters deliver radiant heat that warms your body itself, not just the surrounding air.</p></article>
      <article class="card reveal"><div class="icon">{I["drop"]}</div><h3>Your body responds</h3><p>As your body warms, you may begin to sweat and feel your heart rate increase as it responds to the heat.</p></article>
      <article class="card reveal"><div class="icon">{I["leaf"]}</div><h3>A lower air temperature</h3><p>Infrared saunas generally run at lower air temperatures than traditional saunas, which some people find more comfortable while still enjoying a deep sweat.</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">Fitting it in</span>
      <h2>How could it fit into your routine?</h2>
      <p>Think of an infrared sauna session as a dedicated period of relaxation alongside your usual exercise and wellbeing habits.</p>
      <p>If you're seeing us to manage an injury or musculoskeletal condition, sauna use is an <strong>optional addition, not a substitute</strong> for your prescribed rehabilitation program. Your physio can talk you through how it might sit alongside your plan.</p>
    </div>
    <aside class="note-card reveal">
      <h3>An honest note</h3>
      <p>Evidence for specific benefits such as faster muscle recovery or reduced pain is still limited, so we don't promise these outcomes. We offer the sauna as a space to relax, and we'll always be upfront about what it can and can't do.</p>
    </aside>
  </div>
</section>

<section class="section section-sage">
  <div class="container">
    <div class="safety reveal">
      <div class="safety-icon">{I["alert"]}</div>
      <div>
        <span class="eyebrow">Before you book</span>
        <h2>Is an infrared sauna suitable for everyone?</h2>
        <p>Sauna use exposes your body to heat and can affect hydration, heart rate and blood pressure, so it may not be suitable for everyone.</p>
        <p><strong>Please seek advice from your healthcare professional before using an infrared sauna if you:</strong></p>
        <ul class="check-list warn-list">
          <li>are pregnant</li>
          <li>have a cardiovascular condition</li>
          <li>have difficulty regulating your body temperature</li>
          <li>take medication that may affect how your body responds to heat</li>
        </ul>
        <p style="margin:0">Always follow the safety instructions, and leave the sauna straight away if you feel dizzy, faint or unwell.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Infrared vs traditional</span>
      <h2>How is it different from a traditional sauna?</h2>
      <p class="lead">The main difference is how each sauna produces heat.</p>
    </div>
    <div class="compare reveal" role="table" aria-label="Infrared sauna compared with traditional sauna">
      <div class="compare-row compare-head" role="row">
        <span role="columnheader"></span><span role="columnheader">Infrared sauna</span><span role="columnheader">Traditional sauna</span>
      </div>
      <div class="compare-row" role="row">
        <span role="rowheader">How it heats</span>
        <span role="cell">Infrared heaters warm your body directly, rather than relying mainly on heating the air</span>
        <span role="cell">A heater, often with heated rocks, warms the air around you</span>
      </div>
      <div class="compare-row" role="row">
        <span role="rowheader">Air temperature</span>
        <span role="cell">Generally lower, which some people find more comfortable</span>
        <span role="cell">Generally higher</span>
      </div>
      <div class="compare-row" role="row">
        <span role="rowheader">Steam</span>
        <span role="cell">Dry heat</span>
        <span role="cell">Water may be poured over the rocks to create steam</span>
      </div>
      <div class="compare-row" role="row">
        <span role="rowheader">What your body does</span>
        <span role="cell" class="span-2">Both expose your body to heat and can cause sweating, an increased heart rate and fluid loss</span>
      </div>
    </div>
    <p class="center lead" style="margin-top:2rem">Neither type is automatically better for everyone. The right choice depends on your preferences, your health and how well you tolerate heat.</p>
  </div>
</section>
{SAUNA_CTA}''')

# ---------------------------------------------------------------- GALLERY
page("gallery.html",
 "Gallery | ActivPace Physiotherapy",
 "Photos and videos from ActivPace Physiotherapy in Tranmere: our clinic, classes and rehabilitation exercises.",
 '''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Gallery</span>
    <h1>Photos &amp; videos</h1>
    <p>Have a look around the clinic, our classes and the exercises we use in rehab.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="filters" id="gallery-filters" role="group" aria-label="Filter gallery">
      <button class="filter-btn active" data-filter="all" aria-pressed="true">All</button>
      <button class="filter-btn" data-filter="photos" aria-pressed="false">Photos</button>
      <button class="filter-btn" data-filter="videos" aria-pressed="false">Videos</button>
    </div>
    <div class="gallery-grid" data-gallery data-filters="#gallery-filters"></div>
  </div>
</section>
''' + CTA, GALLERY_JS)

# ---------------------------------------------------------------- CONTACT
page("contact.html",
 "Contact Us | ActivPace Physiotherapy, Tranmere SA",
 "Contact ActivPace Physiotherapy at 182 Glynburn Road, Tranmere SA. Call 08 7082 3633, email reception@activpacephysio.com.au or book online.",
 f'''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Contact us</span>
    <h1>Need physio? Book an appointment today.</h1>
    <p>Book online, give us a call, or drop us a line and we'll get back to you.</p>
    <div class="btn-row"><a class="btn btn-light" data-book href="#">Book an appointment</a></div>
  </div>
</section>

<section class="section">
  <div class="container contact-grid">
    <div class="reveal">
      <h2>Better yet, see us in person!</h2>
      <p class="lead">We love our patients, so feel free to visit during normal business hours.</p>
      <ul class="info-list" style="margin-top:2rem">
        <li><span class="icon">{I["pin"]}</span><div><strong>Address</strong>182 Glynburn Road, Tranmere SA 5073<br><a href="https://www.google.com/maps/dir/?api=1&amp;destination=182+Glynburn+Road+Tranmere+SA" target="_blank" rel="noopener">Get directions →</a></div></li>
        <li><span class="icon">{I["phone"]}</span><div><strong>Phone</strong><a data-phone href="tel:0870823633">08 7082 3633</a></div></li>
        <li><span class="icon">{I["fax"]}</span><div><strong>Fax</strong>08 7123 2981</div></li>
        <li><span class="icon">{I["mail"]}</span><div><strong>Email</strong><a data-email href="mailto:reception@activpacephysio.com.au">reception@activpacephysio.com.au</a></div></li>
        <li><span class="icon">{I["cal"]}</span><div><strong>Opening hours</strong>{hours_list("hours-contact")}</div></li>
      </ul>
    </div>
    <form class="form reveal" data-contact novalidate>
      <h2 style="font-size:1.8rem">Drop us a line!</h2>
      <p style="color:var(--muted)">Request a call back and we'll be in touch.</p>
      <div class="row-2">
        <div><label for="name">Name</label><input id="name" name="name" autocomplete="name" required></div>
        <div><label for="phone">Phone</label><input id="phone" name="phone" type="tel" autocomplete="tel"></div>
      </div>
      <label for="email">Email *</label>
      <input id="email" name="email" type="email" autocomplete="email" required>
      <label for="reason">How can we help?</label>
      <select id="reason" name="reason">
        <option>General enquiry</option>
        <option>Request a call back</option>
        <option>GLA:D / group classes</option>
        <option>Health fund question</option>
      </select>
      <label for="message">Message</label>
      <textarea id="message" name="message" rows="5"></textarea>
      <div class="hp" aria-hidden="true"><label>Leave blank <input name="website" tabindex="-1" autocomplete="off"></label></div>
      <button class="btn btn-primary" type="submit">Send</button>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>

<section class="section section-alt" id="map">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">Find us</span>
      <h2>182 Glynburn Road, Tranmere</h2>
      <p class="lead">Easy to reach from Adelaide's eastern suburbs.</p>
    </div>
    <div class="big-map reveal">
      <iframe src="https://maps.google.com/maps?q=ActivPace%20Physiotherapy%2C%20182%20Glynburn%20Road%2C%20Tranmere%20SA%205073&amp;z=16&amp;output=embed" loading="lazy" title="Map showing ActivPace Physiotherapy, 182 Glynburn Road, Tranmere SA" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
    </div>
    <div class="btn-row" style="justify-content:center">
      <a class="btn btn-primary" href="https://www.google.com/maps/dir/?api=1&amp;destination=182+Glynburn+Road+Tranmere+SA" target="_blank" rel="noopener">Get directions</a>
      <a class="btn btn-outline" href="https://www.google.com/maps/search/?api=1&amp;query=182+Glynburn+Road+Tranmere+SA+5073" target="_blank" rel="noopener">Open in Google Maps</a>
    </div>
  </div>
</section>
''')



# ---------------------------------------------------------------- GLA:D PAGE CONTENT
# Sources: GLA:D Australia flyer (downloads/GLAD-Australia-flyer.pdf) and
# https://gladaustralia.com.au/faq-for-people-with-oa/
GLAD_BODY = f'''
<section class="section">
  <div class="container grid grid-2" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">What is GLA:D®?</span>
      <h2>Best first treatment for hip and knee osteoarthritis.</h2>
      <p class="lead">GLA:D® (Good Life with osteoArthritis: Denmark) is an education and exercise program for people with hip or knee osteoarthritis (OA) symptoms.</p>
      <p>It was developed by researchers in Denmark and brought to Australia in 2016. GLA:D® Australia is a not-for-profit initiative led by La Trobe University, which trains physiotherapists to run the program in their own clinics.</p>
      <p>At ActivPace, the program is run by Ravi Kataria, who has completed GLA:D® training. The exercises are tailored to you, and the skills you learn carry over into everyday life, so you can keep managing your OA long after the program ends.</p>
      <div class="btn-row">
        <a class="btn btn-primary" data-book href="#">Book your GLA:D® assessment</a>
        <a class="btn btn-outline" href="downloads/GLAD-Australia-flyer.pdf" download>Download the flyer (PDF)</a>
      </div>
    </div>
    <a class="flyer-card reveal" href="downloads/GLAD-Australia-flyer.pdf" download aria-label="Download the GLA:D Australia flyer (PDF, 1.9 MB)">
      <img src="assets/img/glad-flyer-preview.jpg" alt="Preview of the GLA:D Australia flyer" width="497" height="702" loading="lazy">
      <span class="flyer-cta">{I["download"].replace('<svg', '<svg width="18" height="18"')} Download flyer · PDF, 1.9 MB</span>
    </a>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">The program</span>
      <h2>What does GLA:D® involve?</h2>
      <p class="lead">An assessment, two education sessions and six weeks of group exercise, followed by a review at three months.</p>
    </div>
    <div class="glad-steps">
      <article class="card reveal"><span class="step-num">1</span><h3>Initial assessment</h3><p>We explain the program and measure your current functional ability, so we can tailor the exercises to you.</p></article>
      <article class="card reveal"><span class="step-num">2</span><h3>2 education sessions</h3><p>Learn about OA, its risk factors, treatment options and self-management strategies, with time to ask questions.</p></article>
      <article class="card reveal"><span class="step-num">3</span><h3>12 group exercise sessions</h3><p>Twice a week for six weeks, about 60 minutes each, in small groups. Ten exercises plus a warm-up and cool-down to build strength, joint control and confidence.</p></article>
      <article class="card reveal"><span class="step-num">4</span><h3>3-month review</h3><p>We check your progress and goals and re-measure your function. You can keep doing the exercises at home whenever you need them.</p></article>
    </div>
    <p class="center glad-note reveal">GLA:D® Australia also asks participants to complete short questionnaires when they register and again at 3 and 12 months, to track changes in pain, function, quality of life and medication use.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">The results</span>
      <h2>What GLA:D® Australia participants report</h2>
      <p class="lead">Average results 12 months after the program, from the GLA:D® Australia Annual Report 2023.</p>
    </div>
    <div class="glad-stats reveal">
      <div class="gstat"><strong>23%<small>hip</small> · 31%<small>knee</small></strong><span>less pain</span></div>
      <div class="gstat"><strong>24%<small>hip</small> · 38%<small>knee</small></strong><span>better quality of life</span></div>
      <div class="gstat"><strong>46%<small>hip</small> · 50%<small>knee</small></strong><span>less pain medication</span></div>
    </div>
    <p class="center glad-note reveal">Fewer people wanted surgery after completing the program. Studies in Scandinavia also found that people who did GLA:D® before a knee replacement recovered more quickly, with similar results before hip replacement. Everyone's results are different.</p>
  </div>
</section>

<section class="section section-sage">
  <div class="container grid grid-2" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">Is it right for me?</span>
      <h2>Who can join?</h2>
      <p>GLA:D® is for anyone with hip and/or knee pain or osteoarthritis symptoms, whatever the severity: mild, moderate or severe. It has helped people of all ages.</p>
      <p>It may not be the best fit if your pain has another cause (such as inflammatory joint disease, a past leg fracture, a tumour, or a soft tissue or connective tissue problem), or if other symptoms like widespread chronic pain are more pronounced than your OA. Parts of the program may still help, and we'll talk through your best options at your assessment.</p>
      <p style="margin:0">Some mild pain during or after a session, for up to 24 hours, is normal, especially at the start.</p>
    </div>
    <div class="profile-card reveal">
      <h3>Cost &amp; claiming</h3>
      <ul class="check-list">
        <li>No doctor's referral is needed to join GLA:D®.</li>
        <li>Private health insurance may help with the cost. Check your cover with your insurer.</li>
        <li>Eligible patients may be able to use Medicare for assessments (an EPC referral from your GP is required).</li>
        <li>Call us on <a data-phone href="tel:0870823633">08 7082 3633</a> for current program pricing.</li>
      </ul>
      <p style="margin:1rem 0 0;color:var(--muted);font-size:.92rem">More answers in the <a href="https://gladaustralia.com.au/faq-for-people-with-oa/" target="_blank" rel="noopener">GLA:D® Australia FAQ</a>.</p>
    </div>
  </div>
</section>
{CTA}'''

# ---------------------------------------------------------------- SERVICE PAGES (coming soon)
for f, n, d in SERVICES:
    others = "".join(f'<li><a href="{of}">{on}</a></li>' for of, on, _ in SERVICES if of != f)
    if f == "service-glad-exercise-program.html":
        page(f, "GLA:D® Exercise Program for Hip & Knee OA | ActivPace Physiotherapy, Tranmere",
             "GLA:D® education and exercise program for hip and knee osteoarthritis at ActivPace Physiotherapy, Tranmere SA. No referral needed. Download the flyer.",
             f'''
<section class="page-hero">
  <div class="container">
    <a class="crumb" href="services.html">← All services</a>
    <span class="eyebrow">Services</span>
    <h1>GLA:D® Exercise Program</h1>
    <p>{d}</p>
    <div class="btn-row"><a class="btn btn-light" data-book href="#">Book an appointment</a><a class="btn btn-outline-light" href="downloads/GLAD-Australia-flyer.pdf" download>Download the flyer</a></div>
  </div>
</section>
''' + GLAD_BODY)
        continue
    page(f, f"{n} | ActivPace Physiotherapy, Tranmere",
     f"{n} at ActivPace Physiotherapy, 182 Glynburn Road, Tranmere SA. {d}",
     f'''
<section class="page-hero">
  <div class="container">
    <a class="crumb" href="services.html">← All services</a>
    <span class="eyebrow">Services</span>
    <h1>{n}</h1>
    <p>{d}</p>
    <div class="btn-row"><a class="btn btn-light" data-book href="#">Book an appointment</a></div>
  </div>
</section>

<section class="section">
  <div class="container grid grid-2" style="align-items:start">
    <div class="coming-soon reveal">
      <span class="soon-badge">Coming soon</span>
      <h2>More about {n} is on its way.</h2>
      <p class="lead">We're putting together the full details for this page. In the meantime, give us a call and we'll happily answer any questions.</p>
      <div class="btn-row">
        <a class="btn btn-primary" data-book href="#">Book online</a>
        <a class="btn btn-outline" data-phone data-keep href="tel:0870823633">Call 08 7082 3633</a>
      </div>
    </div>
    <aside class="profile-card reveal">
      <h3>Other services</h3>
      <ul class="other-services">{others}</ul>
    </aside>
  </div>
</section>
{CTA}''')

# ---------------------------------------------------------------- 404
page("404.html", "Page not found | ActivPace Physiotherapy", "Page not found.", '''
<section class="page-hero" style="padding:7rem 0">
  <div class="container">
    <span class="eyebrow">404</span>
    <h1>We couldn't find that page.</h1>
    <p>It may have moved. Try the homepage, or book an appointment directly.</p>
    <div class="btn-row"><a class="btn btn-light" href="index.html">Go home</a><a class="btn btn-outline-light" data-book href="#">Book online</a></div>
  </div>
</section>
''')
(OUT / "version.json").write_text('{"v":"' + SITE_VERSION + '"}\n')
print("ok", SITE_VERSION)
