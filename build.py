#!/usr/bin/env python3
"""STVN Digital website. All content lives here. Run `python3 build.py` to regenerate site/*.html."""
import html, json, pathlib

SITE = pathlib.Path(__file__).parent / "site"

# ---- switches and facts: most changes are a one-line edit here ------------------------------------------------------
LIVE = True             # True at launch: turns on indexing and the sitemap
HERO = "work"           # hero background: "work" (wall of real sites) or "s" (glass S)
SHOW_PLANS = True       # the monthly plans section
DOMAIN = "https://stvndigital.com"
PHONE, PHONE_TEL = "(239) 524-7382", "+12395247382"
EMAIL = "info@stvndigital.com"
CALENDLY = "https://calendly.com/amirsteve15"
REGION = "Florida & Washington, DC"
TITLE = "STVN Digital | Websites, Custom Tools & AI for Small Business"
DESC = "STVN Digital designs, builds and runs websites, custom tools and AI automations for small businesses in Florida, Washington, DC and beyond."

NAV = [("Projects", "/#projects"), ("Services", "/#services"), ("About", "/#about"), ("Contact", "/#contact")]
PROOF = ["Designed around the next step", "Works on every phone", "Set up for Google and AI search", "Hosted and maintained for you"]
TOOLS = ["Claude", "Make", "n8n", "Twilio", "HubSpot", "Acuity", "Tidio", "Airtable", "Vercel", "Webflow", "Framer"]

# name, year, what, image or video, link
PROJECTS = [
    ("NABME", "2026", "Website", "img", "hq-nabme.jpg", "https://nabme.org"),
    ("NABME Summit", "2026", "Event and registration", "img", "hq-summit.jpg", "https://nabme.org"),
    ("NABME Talent", "2026", "Talent pages", "img", "hq-talent.jpg", "https://nabme.org"),
    ("YK MIR", "2026", "Artist portfolio", "img", "hq-dj-0.jpg", ""),
    ("Summit launch film", "2026", "Motion", "video", "summit-open.mp4", ""),
    ("Before and after", "2026", "Motion", "video", "stvn-before-after.mp4", ""),
]

SERVICES = [
    ("Websites that bring in business", "Custom sites built around one job: getting the call, the booking or the sale. Fast on every phone and easy to keep current."),
    ("Show up where people are looking", "Customers now ask ChatGPT and Perplexity as well as Google. We structure your site and content so those tools can understand your business and point people to it."),
    ("Tools built around how you work", "Online booking, client portals, dashboards, CRM setup and custom apps that connect to the software you already use."),
    ("AI that answers when you can't", "Chatbots trained on your business, voice agents and automations that follow up with leads in seconds, respond to reviews and keep your content on schedule."),
    ("We run it after launch", "Hosting, security, updates, fixes and steady improvements, handled by the person who built it."),
]

STAGES = [
    ("Starting out", "Get online and start winning customers", [
        ("Website design and build", "A custom site with a clear path to call, book or buy."),
        ("Booking and inquiry forms", "Every request lands in one place, ready for you to answer."),
        ("Search foundations", "Clean structure for Google and AI search from day one."),
        ("Lead tracking", "See which pages bring in calls and inquiries."),
    ]),
    ("Outgrown your site", "Replace the site that's holding you back", [
        ("Full redesign", "A new look and clearer pages, built on your real content."),
        ("Careful move", "Old links redirected and email left untouched during the switch."),
        ("Speed and accessibility", "A site that loads fast and works for everyone."),
        ("Forms that connect", "Submissions flow straight into your CRM or spreadsheet."),
    ]),
    ("Buried in admin", "Hand the repetitive work to a system", [
        ("Lead follow-up", "Every new inquiry gets a personal reply within seconds."),
        ("AI chatbot", "Trained on your services, pricing and FAQs, live around the clock."),
        ("Review responses", "Google reviews answered in a tone that sounds like you."),
        ("CRM and scheduling", "Every contact tagged and tracked, with bookings handled."),
    ]),
    ("Want it handled", "One monthly partner for all of it", [
        ("Hosting and security", "Your site stays online, protected and backed up."),
        ("Updates and fixes", "Send the change. It gets done."),
        ("Content on schedule", "Social posts and newsletters written and queued."),
        ("Reporting and strategy", "Regular numbers and a call about what to do next."),
    ]),
]

WHY = [
    ("Built around the next step", "Every page has one job: a call, a booking, an inquiry or a sale."),
    ("Ready for AI search", "Technical SEO and plain, structured content that search engines and AI tools can read."),
    ("One partner, not five vendors", "Design, development, automation, AI and support all come from the same place."),
    ("You talk to the builder", "No account managers and no junior hand-offs. You work directly with the person doing the work."),
]
STATS = [("Under 2 wks", "From first call to live, for most clients"), ("48h", "Average automation setup"), ("$500", "Monthly plans start here"), ("1", "Person who builds it and answers your call")]

# Add real client quotes only: ("Quote", "Name", "Role, Business"). The section appears once this list has entries.
TESTIMONIALS = []

PLANS = [
    ("Essential", "$500", ["Custom website design, build and hosting", "Lead follow-up automation", "Google review responses", "Monthly performance report", "Email support"], False),
    ("Professional", "$1,200", ["Everything in Essential", "Larger website with booking and lead capture", "AI chatbot, trained on your business", "Social content pipeline", "CRM setup and integration", "Bi-weekly strategy call"], True),
    ("Agency", "$2,500", ["Everything in Professional", "Full website with new pages and redesigns as you grow", "Full content calendar", "Email newsletter", "Ad creatives", "Weekly call and priority support"], False),
]

FAQ = [
    ("What does STVN Digital do?", "We design, build and run websites, custom tools and AI automations for businesses that don't have a tech team. Your website is the foundation, and everything else gets added when it solves a real problem."),
    ("Who do you work with?", f"Small businesses, nonprofits and member organizations. We're based in {REGION} and work with clients remotely."),
    ("What comes with every website?", "Custom design, mobile layouts, forms that reach you, search setup, analytics and a clear next step on every page."),
    ("How quickly can you deliver?", "Most clients go from first call to live in under two weeks, and automations average 48 hours to set up. Larger builds get a timeline before work starts."),
    ("Can you guarantee rankings or AI search placement?", "No, and you should be careful with anyone who does. We can make your site fast, clear and easy for search engines and AI tools to understand, which gives you the best chance of being found."),
    ("What happens after launch?", "We can keep running everything: hosting, security, updates, fixes and improvements. You send the request and we handle it."),
    ("How does pricing work?", "Every monthly plan includes web design and starts at $500, with no contracts or setup fees. Custom tools are quoted up front, so you know the scope and cost before anything starts."),
]

NEEDS = [
    ("Website", "M3 6h18v12H3zM3 10h18M7 8h.01"),
    ("Custom tool or dashboard", "M4 4h7v7H4zM13 4h7v4h-7zM13 11h7v9h-7zM4 14h7v6H4z"),
    ("AI automation or chatbot", "M4 5h16v11H9l-5 4zM9 10h.01M15 10h.01"),
    ("AI search visibility", "M10.5 4a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM15.5 15.5 20 20"),
    ("Monthly management", "M5 12a7 7 0 0 1 12-5l2 2M19 12a7 7 0 0 1-12 5l-2-2M19 4v5h-5M5 20v-5h5"),
    ("Something else", "M5 12h.01M12 12h.01M19 12h.01"),
]
BUDGETS = ["Under $1,000", "$1,000 to $2,500", "$2,500 to $5,000", "$5,000 to $10,000", "$10,000+", "Not sure yet"]

# ---- helpers --------------------------------------------------------------------------------------------------------
def e(s):
    return html.escape(str(s).replace("'", "\u2019"))

ARROW = '<svg class="arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
LOGO = 'STVN<span>.</span>'

def btn(label, href, cls=""):
    return f'<a class="btn {cls}" href="{e(href)}">{e(label)}{ARROW}</a>'

def head_block(label, title, cls=""):
    return f'<div class="sec-head rv {cls}"><p class="label">{e(label)}</p><h2>{e(title)}</h2></div>'

def header():
    links = "".join(f'<a href="{h}">{e(n)}</a>' for n, h in NAV)
    return f'''<header class="site-head" id="top">
  <a class="logo" href="/" aria-label="STVN Digital home">{LOGO}</a>
  <nav class="pill" aria-label="Main">{links}</nav>
  <a class="btn head-cta" href="/start-a-project/">Start a Project</a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
</header>
<div class="menu" id="menu" hidden>{links}<a href="/start-a-project/">Start a Project</a></div>'''

def page(path, title, desc, body, schema=None):
    url = DOMAIN + path
    robots = "" if LIVE else '<meta name="robots" content="noindex">'
    ld = f'<script type="application/ld+json">{json.dumps(schema)}</script>' if schema else ""
    icon = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%230F0F0D'/%3E%3Ccircle cx='16' cy='16' r='5' fill='%2314A085'/%3E%3C/svg%3E"
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{robots}
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}/assets/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{icon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700&display=swap">
<link rel="stylesheet" href="/styles.css">{ld}
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">{body}</main>
<script src="/main.js" defer></script>
</body>
</html>
'''

def field(label, name, kind="text", required=False, placeholder="", auto=""):
    req = " required" if required else ""
    star = "" if required else ' <span>optional</span>'
    a = f' autocomplete="{auto}"' if auto else ""
    if kind == "area":
        control = f'<textarea id="{name}" name="{name}" rows="4" placeholder="{e(placeholder)}"{req}></textarea>'
    else:
        control = f'<input id="{name}" name="{name}" type="{kind}" placeholder="{e(placeholder)}"{a}{req}>'
    return f'<div class="field"><label for="{name}">{e(label)}{star}</label>{control}</div>'

def footer_bar():
    return f'<div class="foot-bar"><span>&copy; 2026 STVN Digital LLC</span><span>{e(REGION)}</span><a href="tel:{PHONE_TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>'

def media(p):
    name, _, what, kind, src, _link = p
    if kind == "video":
        return f'<video data-auto muted loop playsinline preload="metadata" poster="/assets/img/{src[:-4]}-poster.jpg" aria-label="{e(name)}, {e(what)} video"><source src="/assets/video/{src}" type="video/mp4"></video>'
    return f'<img src="/assets/img/{src}" alt="{e(name)} {e(what.lower())} screen" loading="lazy">'

def build_home():
    proof = "".join(f"<li>{e(p)}</li>" for p in PROOF)
    tools = "".join(f"<span>{e(t)}</span>" for t in TOOLS)
    cards = ""
    for p in PROJECTS:
        name, year, what, _k, _s, link = p
        tag, end = (f'<a class="card" href="{link}" target="_blank" rel="noopener">', "</a>") if link else ('<div class="card">', "</div>")
        cards += f'{tag}<div class="card-top"><strong>{e(name)}</strong><span>/ {year}</span><em>{e(what)}</em></div><div class="card-media">{media(p)}</div>{end}'
    rows = "".join(f'<li class="svc rv"><span class="num">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(SERVICES, 1))
    tabs, panels = "", ""
    for i, (tab, title, items) in enumerate(STAGES):
        tabs += f'<button role="tab" type="button" id="t{i}" aria-controls="p{i}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=-1"}><span>{i+1:02d}</span>{e(tab)}</button>'
        lis = "".join(f'<li><span class="num">{j:02d}</span><div><h4>{e(a)}</h4><p>{e(b)}</p></div></li>' for j, (a, b) in enumerate(items, 1))
        panels += f'<div class="panel" role="tabpanel" id="p{i}" aria-labelledby="t{i}"><h3>{e(title)}</h3><ol>{lis}</ol></div>'
    why = "".join(f'<div class="why-card rv"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in WHY)
    stats = "".join(f'<div><strong>{e(n)}</strong><span>{e(l)}</span></div>' for n, l in STATS)
    quotes = ""
    if TESTIMONIALS:
        qs = "".join(f'<figure class="quote"><blockquote>{e(q)}</blockquote><figcaption><strong>{e(n)}</strong>{e(r)}</figcaption></figure>' for q, n, r in TESTIMONIALS)
        quotes = f'<section class="wrap sec">{head_block("Testimonials", "What clients say")}<div class="quotes">{qs}</div></section>'
    plans = ""
    if SHOW_PLANS:
        cs = ""
        for n, price, items, featured in PLANS:
            lis = "".join(f"<li>{e(x)}</li>" for x in items)
            flag = '<span class="flag">Most popular</span>' if featured else ""
            cs += f'<div class="plan{" featured" if featured else ""} rv">{flag}<h3>{n}</h3><p class="price">{price}<span>/mo</span></p><ul>{lis}</ul>{btn("Get started", "/start-a-project/", "light" if featured else "")}</div>'
        plans = f'<section class="wrap sec" id="plans">{head_block("Monthly plans", "Flat rates, month to month.")}<p class="sec-note rv">No contracts and no setup fees. Web design is included in every plan. Custom tools are quoted separately.</p><div class="plans">{cs}</div></section>'
    faq = "".join(f'<details class="rv"{" open" if i == 0 else ""}><summary>{e(q)}<i aria-hidden="true"></i></summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))

    body = f'''
<section class="hero hero-{HERO}">
  <img class="hero-art" src="/assets/img/hero-{HERO}.jpg" alt="" fetchpriority="high">
  <div class="hero-in">
    <div class="hero-main">
      <p class="hero-name">STVN Digital</p>
      <h1>Your business, running on autopilot.</h1>
      <p class="hero-lede">We design, build and run your website, custom tools and AI automations, so leads get answered and the work gets done without a tech team.</p>
      {btn("Start a Project", "/start-a-project/")}
    </div>
  </div>
</section>
<section class="proof wrap" aria-label="What every project includes"><ul>{proof}</ul></section>
<section class="tools" aria-label="Tools we build with">
  <p class="label">Tools we build with</p>
  <div class="marquee"><div class="track">{tools}</div><div class="track" aria-hidden="true">{tools}</div></div>
</section>
<section class="reel wrap" id="reel" aria-label="Showreel">
  <div class="reel-frame rv">
    <video id="reel-video" muted loop playsinline preload="metadata" poster="/assets/img/hq-nabme.jpg"><source src="/assets/video/nabme-showcase.mp4" type="video/mp4"></video>
    <div class="reel-ctrl"><button type="button" id="reel-play">Pause</button><button type="button" id="reel-sound">Sound on</button></div>
  </div>
</section>
<section class="wrap sec" id="projects">
  <div class="work-head rv"><h2>Projects</h2><span>2026&copy;</span><p>Websites, launch films and the systems behind them.</p></div>
  <div class="grid">{cards}</div>
</section>
<section class="dark" id="services"><div class="wrap sec">
  {head_block("What we do", "One partner for everything your business runs on online.")}
  <ol class="svcs">{rows}</ol>
  <div class="inline-cta rv"><p>Ready to stop doing it all by hand?</p>{btn("Start your project", "/start-a-project/", "light")}</div>
</div></section>
<section class="wrap sec">
  {head_block("Where you are", "Wherever your business stands, there's a place to start.")}
  <div class="tabs rv"><div class="tablist" role="tablist" aria-label="Where your business is today">{tabs}</div>{panels}</div>
</section>
<section class="dark"><div class="wrap sec">
  {head_block("Why STVN", "One person accountable, from first call to long after launch.")}
  <div class="whys">{why}</div>
  <div class="stats rv">{stats}</div>
</div></section>
<section class="wrap sec about" id="about">
  <p class="label rv">About</p>
  <div class="rv">
    <h2>You talk to the person building it.</h2>
    <p>I started STVN Digital because I kept watching small business owners spend hours every week on tasks a well-built system could handle in seconds.</p>
    <p>Every client gets direct access to me. I build the work myself and stay involved long after launch, so you can move like a much bigger operation without the overhead.</p>
    <p class="sign"><strong>Amir Stevenson</strong>Founder, STVN Digital</p>
  </div>
</section>
{quotes}{plans}
<section class="wrap sec faq">
  <div class="rv"><h2>FAQ</h2><p>A few things people ask before we start.</p></div>
  <div class="faq-list">{faq}</div>
</section>
<footer class="contact" id="contact"><div class="wrap">
  <div class="contact-grid">
    <div>
      <h2>Let&rsquo;s<br>talk</h2>
      <p class="contact-lede">Got a project in mind? Tell us what you need, or <a href="{CALENDLY}" target="_blank" rel="noopener">book a free 30-minute call</a>.</p>
      <ul class="contact-points"><li><strong>A clear plan.</strong> Scope, timeline and cost before anything starts.</li><li><strong>A quick reply.</strong> Usually within a few hours.</li></ul>
    </div>
    <form class="form-card" data-form="Contact Messages">
      <h3>Tell us about your project.</h3>
      {field("Your name", "name", required=True, placeholder="Your name", auto="name")}
      {field("Email", "email", "email", True, "you@company.com", "email")}
      {field("How can we help?", "message", "area", True, "What are you trying to get done?")}
      <button class="btn" type="submit">Send message{ARROW}</button>
    </form>
  </div>
  {footer_bar()}
</div></footer>'''
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfessionalService", "name": "STVN Digital", "url": DOMAIN, "telephone": PHONE_TEL, "email": EMAIL, "description": DESC, "areaServed": ["Florida", "Washington, DC", "United States"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]}
    return page("/", TITLE, DESC, body, schema)

def build_start():
    needs = "".join(f'<label class="need"><input type="checkbox" name="needs" value="{e(n)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg><span>{e(n)}</span></label>' for n, d in NEEDS)
    budgets = "".join(f'<label class="chip"><input type="radio" name="budget" value="{e(b)}"><span>{e(b)}</span></label>' for b in BUDGETS)
    body = f'''
<section class="start"><div class="start-grid">
  <div class="start-side">
    <p class="label">Start a project</p>
    <h1>Start a<br>Project</h1>
    <p>Tell us what you have in mind and we&rsquo;ll figure out the best way to build it. You&rsquo;ll usually hear back within a few hours.</p>
    <p class="start-alt">Rather talk it through? <a href="{CALENDLY}" target="_blank" rel="noopener">Book a free 30-minute call</a> or call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
  </div>
  <form class="start-form" data-form="Project Requests">
    <fieldset><legend>What are you looking to build?</legend><div class="needs">{needs}</div></fieldset>
    <fieldset><legend>Project budget</legend><div class="chips">{budgets}</div></fieldset>
    {field("Tell us more", "details", "area", False, "What are you trying to get done?")}
    <div class="two">{field("Your name", "name", required=True, placeholder="Your name", auto="name")}{field("Email", "email", "email", True, "you@company.com", "email")}</div>
    <div class="two">{field("Phone", "phone", "tel", False, "(555) 555-5555", "tel")}{field("Business", "company", "text", False, "Business name", "organization")}</div>
    <button class="btn light" type="submit">Send your project{ARROW}</button>
  </form>
</div>{footer_bar()}</section>'''
    return page("/start-a-project/", "Start a Project | STVN Digital", "Tell STVN Digital what you want to build: a website, custom tool, AI automation or monthly support.", body)

def build_404():
    body = f'<section class="missing"><h1>Page not found</h1><p>That page may have moved.</p>{btn("Back to home", "/")}</section>'
    return page("/404", "Page not found | STVN Digital", DESC, body)

def write(rel, text):
    f = SITE / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")

write("index.html", build_home())
write("start-a-project/index.html", build_start())
write("404.html", build_404())
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n" if LIVE else "User-agent: *\nDisallow: /\n")
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{DOMAIN}{p}</loc></url>" for p in ["/", "/start-a-project/"]) + "</urlset>\n")
print("built", SITE)
