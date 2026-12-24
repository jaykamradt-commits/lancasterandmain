#!/usr/bin/env python3
"""Builds the Lancaster & Main static site. Run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://lancasterandmain.com"
EMAIL = "info@lancasterandmain.com"
FORM_ACTION = f"https://formsubmit.co/{EMAIL}"

import json
ORG_LD = json.dumps({
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "Organization", "@id": SITE + "/#org", "name": "Lancaster & Main", "url": SITE + "/",
         "logo": SITE + "/assets/lm-icon-512.png", "email": EMAIL,
         "description": "Vendor-neutral ERP selection software and advisory for mid-market companies."},
        {"@type": "WebSite", "@id": SITE + "/#site", "name": "Lancaster & Main", "url": SITE + "/",
         "publisher": {"@id": SITE + "/#org"}},
    ],
})
HUB_LD = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "ERP Selection Hub",
    "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
    "url": SITE + "/erp-selection-hub/",
    "description": "A nine-stage workspace that takes mid-market teams from ERP discovery to a signed contract: requirements, RFP, vendor responses, scripted demos, five-year cost, partner selection, contract review and a decision package.",
    "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/assets/hub-dashboard.jpg",
}) + "</script>"

NAV = [("/", "Home"), ("/erp-selection-hub/", "ERP Selection Hub"), ("/about/", "About"), ("/contact/", "Contact")]


def page(path, title, desc, body, schema="", noindex=False):
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a>' for h, t in NAV
    )
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:site_name" content="Lancaster &amp; Main">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
{'<meta name="robots" content="noindex">' if noindex else ''}
<script type="application/ld+json">{ORG_LD}</script>
{schema}
<link rel="icon" type="image/png" sizes="32x32" href="/assets/lm-favicon-32.png">
<link rel="apple-touch-icon" href="/assets/lm-icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Open+Sans:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<header class="site-head">
  <div class="wrap">
    <a class="brand" href="/" aria-label="Lancaster &amp; Main home"><img src="/assets/lm-logo-horizontal-white.png" alt="Lancaster &amp; Main" width="227" height="44"></a>
    <button class="menu-btn" aria-label="Open menu" aria-expanded="false" onclick="var n=document.getElementById('nav');n.classList.toggle('open');this.setAttribute('aria-expanded',n.classList.contains('open'))">&#9776;</button>
    <nav class="nav" id="nav" aria-label="Main">{nav}<a class="btn" href="/contact/">Book a Call</a></nav>
  </div>
</header>
<main>
{body}
</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img src="/assets/lm-logo-horizontal-white.png" alt="Lancaster &amp; Main" width="206" height="40">
        <p>Vendor-neutral ERP selection for mid-market teams.</p>
      </div>
      <div>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/erp-selection-hub/">ERP Selection Hub</a></li>
          <li><a href="/about/">About</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
      </div>
      <div>
        <ul>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="/contact/">Book a 30-minute strategy call</a></li>
          <li><a href="/privacy-policy/">Privacy Policy</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">&copy; 2026 Lancaster &amp; Main. All rights reserved.</div>
  </div>
</footer>
</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)


def shot(src, alt, label="ERP Selection Hub", w=1080, h=615, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<div class="shot"><div class="bar"><i></i><i></i><i></i><span>{label}</span></div><img src="{src}" alt="{alt}" width="{w}" height="{h}" {load}></div>'


CTA = """
<section class="dark on-dark">
  <div class="wrap center narrow">
    <h2>Start your ERP selection right.</h2>
    <p class="lede">We are taking on a small group of founding clients, with pricing scoped to your selection. Start with a 30-minute working conversation, not a product demo.</p>
    <a class="btn" href="/contact/">Book a 30-minute strategy call</a>
  </div>
</section>"""

TILES = [
    ("Requirements", "Capture requirements by process area and score every vendor against them."),
    ("Scripted demos", "Vendors demo your scenarios, and every evaluator scores on the same card."),
    ("Partner risk", "Compare implementation partners on method, team and references, not the pitch."),
    ("Contract review", "Check the SOW and order form against your requirements before you sign."),
    ("Decision package", "Scores, five-year cost and risk in one executive summary for the final call."),
    ("Selection timeline", "Every stage, owner and date in one view, so the selection stays on schedule."),
]

STAGES = [
    ("Discovery & Profile", "Define your organization, go-live target, team capacity and the business case for change."),
    ("Requirements & Market Fit", "Build a requirements register by process area from a seeded library, and confirm what really matters."),
    ("RFP Build & Distribution", "Generate a structured RFP from your requirements and a schedule checked against your go-live date."),
    ("RFP Response Analysis", "See every vendor answer side by side and surface the must-have gaps before demos begin."),
    ("Demo Management", "Run scripted demos tied to your requirements and score what each vendor proved, not what they claimed."),
    ("Pricing Evaluation", "Build a five-year cost model across software, implementation and support, with negotiation points and the reason for each."),
    ("Implementation Partner Selection", "Score implementation partners on a guide that says what a 1 and a 5 look like."),
    ("Software Contract & SOW Review", "Check the contract and statement of work against a practitioner-built checklist before anyone signs."),
    ("Final Decision Package", "Compile a weighted, evidence-backed decision your leadership team can review, approve and sign."),
]

# ---------- Home ----------
tiles = "".join(f'<div class="tile"><h3>{t}</h3><p>{d}</p></div>' for t, d in TILES)
page("/", "ERP Selection Software for Mid-Market Teams | Lancaster & Main",
     "Run your ERP selection with evidence, not guesswork. Requirements, vendor answers, scripted demos, five-year cost and contract review in one workspace.",
     f"""
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <div class="eyebrow">ERP Selection Hub</div>
      <h1>Run your ERP selection with evidence, not guesswork.</h1>
      <p class="lede">Requirements, vendor answers, scripted demos, five-year cost and contract review in one workspace. Built by practitioners for mid-market teams.</p>
      <div class="actions"><a class="btn" href="/contact/">Book a 30-minute strategy call</a><a class="btn ghost" href="#intro">Watch the 90-second intro</a></div>
    </div>
    {shot('/assets/hub-dashboard.jpg', 'ERP Selection Hub engagement dashboard showing the selection outcome, timeline and stage progress', eager=True)}
  </div>
</section>

<section class="white" id="intro">
  <div class="wrap center">
    <h2>See the Hub in 90 seconds</h2>
    <p class="lede">The whole selection in one place, from discovery to a signed decision.</p>
    <div class="video"><video controls preload="none" playsinline poster="/assets/lm-intro-poster.jpg"><source src="/assets/lm-intro.mp4" type="video/mp4">Your browser does not support video.</video></div>
  </div>
</section>

<section>
  <div class="wrap narrow center">
    <h2>ERP selection that starts filled in, not blank.</h2>
    <p class="lede">Free checklists hand you a blank page. The Hub comes loaded with requirements by process, RFP questions, demo scripts, scorecards, a five-year cost model and a contract checklist, so your team reviews and adjusts instead of starting from scratch.</p>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <div class="center"><h2>Inside the Hub</h2><p class="lede">What the most successful selection teams keep on record, in one workspace.</p></div>
    <div class="tiles">{tiles}</div>
    <p class="center" style="margin-top:36px"><a class="btn ghost" href="/erp-selection-hub/">See all nine stages</a></p>
  </div>
</section>
{CTA}""")

# ---------- Hub ----------
stages = "".join(f'<li><span class="n">{i}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, (t, d) in enumerate(STAGES, 1))
page("/erp-selection-hub/", "ERP Selection Hub: Nine Stages from Discovery to Signed Contract | Lancaster & Main",
     "ERP Selection Hub guides mid-market manufacturers, distributors and contractors through nine stages, from the first conversation to a signed contract.",
     f"""
<section class="hero">
  <div class="wrap narrow center">
    <div class="eyebrow">The platform</div>
    <h1>Nine stages. One workspace. A selection your team can defend.</h1>
    <p class="lede">ERP Selection Hub guides mid-market manufacturers, distributors and contractors from the first internal conversation to a signed contract.</p>
    <a class="btn" href="/contact/">Book a 30-minute strategy call</a>
  </div>
</section>

<section class="white">
  <div class="wrap two">
    <div><h2>How it works</h2><ol class="stages">{stages}</ol></div>
    <div class="sticky">
      {shot('/assets/hub-responses.jpg', 'RFP Response Analysis: every vendor answer side by side, grouped by process area', w=1080, h=823)}
      <p class="caption">Stage 4, RFP Response Analysis: vendor answers side by side, filtered to what needs attention. Sample data.</p>
    </div>
  </div>
</section>

<section id="walkthrough">
  <div class="wrap narrow center">
    <h2>See the full walkthrough</h2>
    <p class="lede">We walk serious selection teams through the complete Hub, all nine stages on a sample engagement, in a private 30-minute session.</p>
    <a class="btn" href="/contact/">Request a private walkthrough</a>
  </div>
</section>
{CTA}""", schema=HUB_LD)

# ---------- About ----------
page("/about/", "About Lancaster & Main: 25 Years Client-Side ERP",
     "Lancaster & Main helps mid-market companies run ERP selections on evidence instead of vendor pitches. 25 years on the client side of ERP.",
     f"""
<section class="hero">
  <div class="wrap narrow">
    <div class="eyebrow">About</div>
    <h1>Built on 25 years of client-side ERP.</h1>
    <p class="lede">Lancaster &amp; Main helps mid-market companies run ERP selections on evidence instead of vendor pitches.</p>
  </div>
</section>
<section class="white">
  <div class="wrap narrow prose">
    <h2>Why we built ERP Selection Hub</h2>
    <p>The strongest selection teams treat the decision as a structured process: confirmed requirements, comparable vendor answers, scripted demos, a five-year cost view and a contract checked before signature.</p>
    <p>Our background is 25 years on the client side of ERP in manufacturing, food and beverage, and construction: shop floor data capture, supply chain, warehouse management and multi-site rollouts. We have sat in the buyer's chair, and the Hub is built the way we wished our own selections had run.</p>
    <h2>Our approach</h2>
    <p>Vendors should answer to your requirements, not the other way around. Each stage leaves a record: weighted requirements, comparable RFP answers, demo scorecards, five-year cost and a decision package your leadership can sign off on.</p>
    <h2>Vendor-neutral</h2>
    <p>We are not tied to any ERP vendor or implementation partner. The Hub works the same whichever systems you are comparing.</p>
  </div>
</section>
{CTA}""")

# ---------- Contact ----------
page("/contact/", "Book a Strategy Call | Lancaster & Main",
     "Book a 30-minute working session on your ERP selection: your current system, timeline and team capacity. No pitch, no obligation.",
     f"""
<section class="hero">
  <div class="wrap two">
    <div>
      <div class="eyebrow">Contact</div>
      <h1>Book a 30-minute strategy call.</h1>
      <p class="lede">Tell us where you are in your selection. We will follow up within one business day to set a time.</p>
      <div class="card" style="margin-top:28px">
        <h3>What to expect</h3>
        <ul class="checks">
          <li>A working session on your current system, timeline and team capacity.</li>
          <li>Straight input on where your selection stands and what the next step should be.</li>
          <li>No pitch and no obligation.</li>
        </ul>
        <p style="margin:0;color:var(--muted)">Prefer email? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      </div>
    </div>
    <div class="card">
      <form action="{FORM_ACTION}" method="POST">
        <input type="hidden" name="_subject" value="New strategy call request from lancasterandmain.com">
        <input type="hidden" name="_next" value="{SITE}/thanks/">
        <input type="hidden" name="_template" value="table">
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="row2">
          <div><label for="name">Name</label><input id="name" name="name" required autocomplete="name"></div>
          <div><label for="email">Work email</label><input id="email" name="email" type="email" required autocomplete="email"></div>
        </div>
        <div class="row2">
          <div><label for="company">Company</label><input id="company" name="company" autocomplete="organization"></div>
          <div><label for="erp">Current ERP</label><input id="erp" name="current_erp" placeholder="For example QuickBooks, Sage, Epicor"></div>
        </div>
        <div><label for="msg">Where are you in your selection?</label><textarea id="msg" name="message"></textarea></div>
        <div><button class="btn" type="submit">Send request</button></div>
      </form>
    </div>
  </div>
</section>""")

# ---------- Thanks ----------
page("/thanks/", "Thanks | Lancaster & Main", "Thanks for reaching out to Lancaster & Main.", """
<section class="hero"><div class="wrap narrow center">
  <h1>Thanks. We will be in touch.</h1>
  <p class="lede">We will reply within one business day to set up your strategy call.</p>
  <a class="btn ghost" href="/erp-selection-hub/">Explore the Hub</a>
</div></section>""", noindex=True)

# ---------- Privacy ----------
page("/privacy-policy/", "Privacy Policy | Lancaster & Main",
     "How Lancaster & Main collects, uses and protects information submitted through lancasterandmain.com.",
     f"""
<section class="white">
  <div class="wrap narrow prose">
    <h1>Privacy Policy</h1>
    <p>Effective December 24, 2026</p>
    <p>Lancaster &amp; Main ("we", "us") operates lancasterandmain.com. This policy explains what information we collect through this website, how we use it, and the choices you have.</p>
    <h2>Information we collect</h2>
    <p>When you use our contact form, we collect the details you choose to send: your name, email address, company, current ERP system and your message. Our hosting provider may also record basic technical data, such as IP address and browser type, to deliver and secure the site.</p>
    <h2>How we use it</h2>
    <p>We use what you send us to reply to your inquiry, schedule a strategy call and provide information about ERP Selection Hub that you ask for. We do not sell your personal information.</p>
    <h2>Who we share it with</h2>
    <p>We share information only with service providers that help us run this website and respond to you, such as our website host and the service that delivers contact form messages to our inbox, and only as needed for those services. We may also disclose information if the law requires it.</p>
    <h2>How long we keep it</h2>
    <p>We keep contact form submissions for as long as needed to respond and follow up on your inquiry, and then delete them unless we have an ongoing business relationship with you.</p>
    <h2>Your choices</h2>
    <p>You can ask us to see, correct or delete the personal information you have sent us, or to stop contacting you, by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
    <h2>Changes to this policy</h2>
    <p>If we change this policy, we will post the new version on this page with a new effective date.</p>
  </div>
</section>""")

# 404, robots, sitemap, CNAME
page("/404/", "Page not found | Lancaster & Main", "Page not found.", """
<section class="hero"><div class="wrap narrow center"><h1>Page not found.</h1><p class="lede">That page doesn't exist.</p><a class="btn" href="/">Go to the homepage</a></div></section>""", noindex=True)
(ROOT / "404.html").write_text((ROOT / "404" / "index.html").read_text())
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/erp-selection-hub/", "/about/", "/contact/", "/privacy-policy/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-24</lastmod></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "CNAME").write_text("lancasterandmain.com")
print("built")
