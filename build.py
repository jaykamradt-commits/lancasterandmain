#!/usr/bin/env python3
"""Builds the Lancaster & Main static site. Run: python3 build.py"""
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://lancasterandmain.com"
EMAIL = "info@lancasterandmain.com"
FORM_ACTION = "https://formsubmit.co/7bfa7ee50e921e8695fe89a54617ce76"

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

NAV = [("/", "Home"), ("/services/", "Services"), ("/erp-selection-hub/", "ERP Selection Hub"), ("/free-tools/", "Free Tools"), ("/about/", "About"), ("/contact/", "Contact")]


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
        <p>ERP selection and advisory for mid-market teams.</p>
      </div>
      <div>
        <ul>
          <li><a href="/">Home</a></li>
          <li><a href="/services/">Services</a></li>
          <li><a href="/erp-selection-hub/">ERP Selection Hub</a></li>
          <li><a href="/free-tools/">Free Tools</a></li>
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

# Selection leads. Each offer: anchor, name, short text for the home page.
SERVICES = [
    ("selection", "ERP Selection", "Choose the right system and implementation partner, with evidence behind every score."),
    ("contract-negotiation", "Contract Negotiation", "Lower the price and fix the terms before you sign, with a record of what you saved."),
    ("change-management", "Change Management", "Get your people ready before the system arrives, and using it after it does."),
    ("implementation-advisory", "Implementation Advisory", "An experienced advisor on your side of the table while your partner builds."),
    ("recovery-optimization", "ERP Recovery & Optimization", "Settle a rough go-live, turn around a struggling ERP, or get more from one that works."),
]

SERVICES_CTA = """
<section class="dark on-dark">
  <div class="wrap center narrow">
    <h2>Not sure where to start?</h2>
    <p class="lede">Tell us where your ERP project stands. We will tell you what we would do next, even if that is nothing yet.</p>
    <a class="btn" href="/contact/">Book a 30-minute strategy call</a>
  </div>
</section>"""


def offers(items):
    return '<ol class="stages plain">' + "".join(f"<li><div><h3>{t}</h3><p>{d}</p></div></li>" for t, d in items) + "</ol>"


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


# ---------- Home ----------
service_tiles = "".join(
    f'<a class="tile" href="/services/#{a}" style="text-decoration:none"><h3>{t.replace("&", "&amp;")}</h3><p>{d}</p></a>' for a, t, d in SERVICES)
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

<section>
  <div class="wrap">
    <div class="center"><h2>Help at every phase</h2><p class="lede">Selection is where we start. We can stay with you through the contract, the change, the implementation and what comes after go-live.</p></div>
    <div class="tiles">{service_tiles}</div>
    <p class="center" style="margin-top:36px"><a class="btn ghost" href="/services/">See all services</a></p>
  </div>
</section>

<section class="white">
  <div class="wrap">
    <div class="center"><h2>Free ERP selection tools</h2><p class="lede">Start with a guide. When you want the work done for you, the Hub starts filled in.</p></div>
    <div class="tiles">
      <a class="tile" href="/tco-calculator/" style="text-decoration:none"><h3>ERP 5-Year TCO Calculator</h3><p>Compare up to three finalists over five years, with negotiation points built in.</p></a>
      <a class="tile" href="/erp-checklist/" style="text-decoration:none"><h3>ERP Selection Checklist</h3><p>Six steps from scope to signed contract, in the order that keeps a selection defensible.</p></a>
      <a class="tile" href="/erp-rfp-guide/" style="text-decoration:none"><h3>ERP RFP Guide</h3><p>What to put in an ERP RFP so vendor answers can be compared side by side.</p></a>
    </div>
    <p class="center" style="margin-top:28px"><a class="btn ghost" href="/free-tools/">See all free tools</a></p>
  </div>
</section>
{CTA}""")

# ---------- Services ----------
page("/services/", "ERP Services: Selection, Negotiation, Change Management, Advisory | Lancaster & Main",
     "ERP selection, contract negotiation, change management, implementation advisory and ERP recovery for mid-market companies. Client-side help at every phase.",
     f"""
<section class="hero">
  <div class="wrap narrow center">
    <div class="eyebrow">Services</div>
    <h1>On your side of the table, from first idea to well after go-live.</h1>
    <p class="lede">Start with the right decision. Then keep someone in the room who works for you, not for the software vendor or the implementation partner.</p>
    <p class="jump"><a href="#selection">Selection</a><a href="#contract-negotiation">Contract Negotiation</a><a href="#change-management">Change Management</a><a href="#implementation-advisory">Implementation Advisory</a><a href="#recovery-optimization">Recovery &amp; Optimization</a></p>
  </div>
</section>

<section class="white" id="selection">
  <div class="wrap two">
    <div>
      <div class="eyebrow">Start here</div>
      <h2>ERP Selection</h2>
      <p class="lede">Choose the system and the implementation partner with evidence your leadership team can defend.</p>
      <p>We run your selection in the ERP Selection Hub, our nine-stage workspace. Your team, the vendors and the evaluators all work from the same requirements and the same scorecards.</p>
      {checks(["Requirements by business process, ranked by what matters most",
               "An RFP that gives you answers you can compare",
               "Scripted demos, scored on what each vendor proved",
               "Five-year cost, partner selection and contract review",
               "One decision package for your executives or board"])}
      <a class="btn" href="/erp-selection-hub/">See the ERP Selection Hub</a>
    </div>
    <div class="sticky">
      {shot('/assets/hub-responses.jpg', 'RFP Response Analysis: every vendor answer side by side, grouped by process area', w=1080, h=823)}
      <p class="caption">Vendor answers side by side in the Hub. Sample data.</p>
    </div>
  </div>
</section>

<section id="contract-negotiation">
  <div class="wrap two">
    <div class="sticky">
      <div class="eyebrow">Before you sign</div>
      <h2>Contract Negotiation</h2>
      <p class="lede">The vendor negotiates contracts every week. You may do it once in ten years. We even that up.</p>
      <p>We review the software contract and the statement of work, tell you what to ask for, and work with you until the price and the terms are ones you can live with. You make the decisions and you sign.</p>
      <div class="card">
        <h3>You see exactly what was saved</h3>
        <p style="margin:0;color:var(--muted)">Before we start, you confirm the vendor's first written quote as the starting point. After you sign, you get a statement comparing it with the final price. Our fee is a fixed amount plus a share of the software savings, up to a limit we agree with you in writing. If the software price does not come down, there is no share to pay.</p>
      </div>
    </div>
    <div>{offers([
        ("Quote and SOW review", "Every line checked against what you need: users, modules, hours, assumptions and what was left out."),
        ("A negotiation plan", "What to ask for, in what order, and what you can offer in return."),
        ("Software price", "Discounts, user counts and the committed term, compared for the same scope."),
        ("Terms that protect you later", "Limits on yearly increases, fixed prices for adding users, and the right to take your data with you."),
        ("Implementation terms", "Payments tied to finished work, and clear rules for change orders."),
        ("Savings Record", "First quote, signed price and every term you won, kept in one place."),
    ])}<p class="caption" style="text-align:left">We are not a law firm. Your attorney should review the contracts before you sign.</p></div>
  </div>
</section>

<section class="white" id="change-management">
  <div class="wrap two">
    <div class="sticky">
      <div class="eyebrow">Before, during and after</div>
      <h2>Change Management</h2>
      <p class="lede">The software is only half of the project. The other half is whether your people understand it, trust it and use it.</p>
      <p>Start before you choose a system, while your team can still shape the decision. Take the whole program, or begin with the Readiness Check.</p>
      <div class="card">
        <h3>A good first step: the Readiness Check</h3>
        <p style="margin:0;color:var(--muted)">A five-minute survey for your team and a review of ten project basics. You get a report showing where you are ready, where you are not, and what to do next. Names are never attached to answers.</p>
      </div>
    </div>
    <div>{offers([
        ("Readiness Check", "Find out how prepared your people and your project are, by team and by level."),
        ("Leadership alignment", "Agree on why you are doing this, what success looks like and what each sponsor will do."),
        ("Stakeholder and impact map", "See which teams change the most, what changes for them and who owns it."),
        ("Communication plan", "The right message to each group, from the right person, before the rumors start."),
        ("Training plan", "What each role needs to learn, how they will learn it and when."),
        ("Change champions", "Respected people in each department who test early, answer questions and bring back the truth."),
        ("Resistance and risk tracking", "Concerns written down, traced to their cause and answered."),
        ("Adoption after go-live", "Check who is using the system, find out why others are not, and coach where it counts."),
    ])}</div>
  </div>
</section>

<section id="implementation-advisory">
  <div class="wrap two">
    <div class="sticky">
      <div class="eyebrow">While your partner builds</div>
      <h2>Implementation Advisory</h2>
      <p class="lede">Your implementation partner manages their project. We help you manage yours.</p>
      <p>We advise your sponsor and project lead from kickoff to go-live. We do not configure the system, so when we say you are ready, or not ready, we have no build work to protect.</p>
    </div>
    <div>{offers([
        ("Project setup", "Charter, roles, decision rights and a steering committee that makes decisions."),
        ("Holding to what was sold", "Your requirements, the vendor's promises and the contract, checked against what gets delivered."),
        ("Risks, issues and decisions", "One current list with owners and dates, so nothing important gets lost between meetings."),
        ("Quality checkpoints", "An outside look at data, testing, training and open defects before each milestone."),
        ("Go or no-go", "Clear criteria agreed early, and a straight recommendation when the date arrives."),
    ])}</div>
  </div>
</section>

<section class="white" id="recovery-optimization">
  <div class="wrap">
    <div class="narrow">
      <div class="eyebrow">After go-live</div>
      <h2>ERP Recovery &amp; Optimization</h2>
      <p class="lede">Going live is not the finish line. Wherever you are after it, there is a way forward that does not begin with buying another system.</p>
    </div>
    <div class="tiles">
      <div class="tile"><h3>Stabilize</h3><p class="when">You went live recently and it is rough.</p>{checks(["A health check of roles, workflows, integrations, reports and data", "Issues sorted by business impact, with owners", "A weekly rhythm until the noise settles"])}</div>
      <div class="tile"><h3>Recover</h3><p class="when">The project is stuck, or people have gone back to spreadsheets.</p>{checks(["An honest review of what went wrong", "An assessment of your partner and your own team", "Quick wins, a realistic new timeline and a relaunch plan"])}</div>
      <div class="tile"><h3>Optimize</h3><p class="when">It works, but you expected more from it.</p>{checks(["Results compared with the original business case", "Manual work worth automating or integrating", "A 12-month roadmap your leaders can fund"])}</div>
    </div>
  </div>
</section>
{SERVICES_CTA}""")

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
     "Book a 30-minute working session on your ERP project: your current system, timeline and team capacity. No pitch, no obligation.",
     f"""
<section class="hero">
  <div class="wrap two">
    <div>
      <div class="eyebrow">Contact</div>
      <h1>Book a 30-minute strategy call.</h1>
      <p class="lede">Tell us where your ERP project stands. We will follow up within one business day to set a time.</p>
      <div class="card" style="margin-top:28px">
        <h3>What to expect</h3>
        <ul class="checks">
          <li>A working session on your current system, timeline and team capacity.</li>
          <li>Straight input on where you stand and what the next step should be.</li>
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
        <div><label for="msg">Where does your ERP project stand?</label><textarea id="msg" name="message"></textarea></div>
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


# ---------- Free tools ----------

def steps_html(items):
    return '<ol class="steps">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in items) + "</ol>"

def tool_cta(text, btn="/tco-calculator/", label="Open the TCO calculator"):
    return f"""<div class="tool-cta"><p style="margin:0 0 14px">{text}</p><a class="btn" href="{btn}">{label}</a> <a class="btn ghost" href="/erp-selection-hub/">See ERP Selection Hub</a></div>"""

HUB_NOTE = "These guides are a blank page. ERP Selection Hub starts filled in, with requirements by process, RFP questions, demo scripts and scorecards ready for your team to review."

TOOLS = [
    ("/tco-calculator/", "ERP 5-Year TCO Calculator", "Compare up to three ERP finalists over five years, with negotiation points built in."),
    ("/erp-checklist/", "ERP Selection Checklist", "Six steps from scope to signed contract, in the order that keeps a selection defensible."),
    ("/erp-rfp-guide/", "ERP RFP Guide", "What to put in an ERP RFP so vendor answers can be compared side by side."),
    ("/erp-demo-scoring/", "How to Score ERP Demos", "Scripts, checkpoints and a claim check that turn vendor demos into evidence."),
]
tool_tiles = "".join(f'<a class="tile" href="{h}" style="text-decoration:none"><h3>{t}</h3><p>{d}</p></a>' for h, t, d in TOOLS)

page("/free-tools/", "Free ERP Selection Tools: TCO Calculator, Checklist, RFP and Demo Guides | Lancaster & Main",
     "Free ERP selection tools: a five-year TCO calculator, a selection checklist, an RFP guide and a demo scoring guide.",
     f"""
<section class="hero"><div class="wrap narrow center">
  <div class="eyebrow">Free tools</div>
  <h1>Free ERP selection tools</h1>
  <p class="lede">Practical guides for each step of a selection, from the team behind ERP Selection Hub.</p>
</div></section>
<section class="white"><div class="wrap"><div class="tiles" style="grid-template-columns:repeat(2,1fr)">{tool_tiles}</div>
<div class="tool-cta center" style="max-width:760px;margin-left:auto;margin-right:auto"><p style="margin:0 0 14px">{HUB_NOTE}</p><a class="btn" href="/erp-selection-hub/">See ERP Selection Hub</a></div></div></section>
{CTA}""")

page("/erp-checklist/", "ERP Selection Checklist: 6 Steps to a Defensible Decision | Lancaster & Main",
     "A six-step ERP selection checklist, from scope to signed contract, in the order that keeps the decision defensible.",
     f"""
<section class="hero"><div class="wrap narrow">
  <div class="eyebrow">Free tool</div>
  <h1>ERP selection checklist: discovery to signed contract</h1>
  <p class="lede">Six steps, in the order the most successful selection teams run them.</p>
</div></section>
<section class="white"><div class="wrap narrow">
{steps_html([
  ("Define scope before vendors", "Write down company profile, entities, locations, users by role, go-live date and budget range. Vendors should respond to your boundaries, not set them."),
  ("Capture requirements by process", "Gather must-have and should-have requirements by process area: order to cash, procure to pay, plan to produce, record to report. Give each one an owner."),
  ("Build the long list on fit", "Shortlist vendors on documented fit for your industry, size and requirements, not on familiarity or whoever called first."),
  ("Send one structured RFP", "Every vendor answers the same requirements on the same scale: native, configuration, workaround, roadmap or not available. That makes answers comparable."),
  ("Script and score the demos", "Turn demo requirements into scenarios with checkpoints. Every evaluator scores each checkpoint as proven, partial, failed or not shown before the debrief."),
  ("Price, partner, contract, decide", "Compare five-year cost with the TCO calculator, evaluate the implementation partner as its own selection, review the SOW for risk, then document why the winner won."),
])}
{tool_cta(HUB_NOTE)}
</div></section>
{CTA}""")

page("/erp-rfp-guide/", "ERP RFP Guide: What to Include So Answers Compare | Lancaster & Main",
     "What to put in an ERP RFP so vendor answers can be compared side by side: scope, requirements register, response scale, pricing format and demo timeline.",
     f"""
<section class="hero"><div class="wrap narrow">
  <div class="eyebrow">Free tool</div>
  <h1>What goes in an ERP RFP</h1>
  <p class="lede">Six sections that make vendor answers comparable, line by line.</p>
</div></section>
<section class="white"><div class="wrap narrow">
{steps_html([
  ("Company and scope summary", "Entities, locations, users by role, current systems, integrations and go-live target. Vendors price and staff from this page, so make it complete."),
  ("A requirements register", "Every requirement gets an ID, a process area, a priority (must have or should have) and a plain-language description. This is the core of the RFP."),
  ("A fixed response scale", "Vendors answer each requirement as native, configuration, customization, third party, roadmap or not available, with a comment. No free-form essays."),
  ("Pricing in your format", "Give vendors one pricing sheet: subscription by user type, modules, implementation, support and renewal increases for years two to five. Then run it through the TCO calculator."),
  ("Implementation approach", "Ask who will be on the project, their experience in your industry, the methodology, the timeline and how change orders are handled."),
  ("Demo scenarios and timeline", "Tell vendors which scenarios they will demo and when responses are due. Teams that publish the timeline get faster, cleaner answers."),
])}
{tool_cta(HUB_NOTE)}
</div></section>
{CTA}""")

page("/erp-demo-scoring/", "How to Score ERP Demos: Scripts, Checkpoints, Claim Check | Lancaster & Main",
     "How to score ERP vendor demos: script from your requirements, add checkpoints, use a four-level scale, score before the debrief and run a claim check.",
     f"""
<section class="hero"><div class="wrap narrow">
  <div class="eyebrow">Free tool</div>
  <h1>How to score ERP demos</h1>
  <p class="lede">Turn vendor demos into evidence your team can compare.</p>
</div></section>
<section class="white"><div class="wrap narrow">
{steps_html([
  ("Script from your requirements", "Build scenarios from the requirements you flagged for demo, grouped by process area. The vendor follows your script, not their standard tour."),
  ("Add checkpoints to every scenario", "Each scenario lists what must be shown on screen. Put the vendor's RFP answer next to each checkpoint so evaluators can compare claim and proof."),
  ("Use a four-level scale", "Proven, partial, failed or not shown. A simple scale gets used the same way by every evaluator; ten-point scales drift by the second day."),
  ("Score before the debrief", "Every evaluator scores alone, in writing, before the group talks. Otherwise the loudest voice in the room becomes the score."),
  ("Run the claim check", "Anything answered as native in the RFP but not proven in the demo gets flagged. Those items become negotiation levers or must-verify items before contract."),
  ("Decide who advances", "Close the demo stage on a decision: who moves to pricing and why. Then compare finalists over five years with the TCO calculator."),
])}
{tool_cta(HUB_NOTE)}
</div></section>
{CTA}""")

CALC_JS = r"""
<script>
(function(){
  var F=['Finalist A','Finalist B','Finalist C'];
  var fields=[['users','Licensed users',50],['peruser','Subscription per user per year ($)',1200],['platform','Platform and module fees per year ($)',15000],['impl','Implementation, one time ($)',150000],['recurring','Support, integrations, hosting per year ($)',10000],['inc','Annual renewal increase (%)',5]];
  var tb=document.getElementById('tco-body');
  var names=document.getElementById('tco-names');
  F.forEach(function(n,i){var th=document.createElement('th');th.className='name';th.innerHTML='<input aria-label="Finalist '+(i+1)+' name" value="'+n+'" data-i="'+i+'" data-k="name">';names.appendChild(th);});
  fields.forEach(function(f){var tr=document.createElement('tr');tr.innerHTML='<td>'+f[1]+'</td>'+F.map(function(_,i){return '<td><input type="number" min="0" step="any" aria-label="'+f[1]+', finalist '+(i+1)+'" data-i="'+i+'" data-k="'+f[0]+'" value="'+(i===0?f[2]:'')+'"></td>';}).join('');tb.appendChild(tr);});
  function v(i,k){var e=document.querySelector('[data-i="'+i+'"][data-k="'+k+'"]');return parseFloat(e&&e.value)||0;}
  function nm(i){return document.querySelector('[data-i="'+i+'"][data-k="name"]').value||F[i];}
  var $=function(n){return '$'+Math.round(n).toLocaleString('en-US');};
  function calc(){
    var res=F.map(function(_,i){
      var users=v(i,'users'),annual=users*v(i,'peruser')+v(i,'platform')+v(i,'recurring'),inc=v(i,'inc')/100,years=[],tot=0;
      for(var y=0;y<5;y++){var c=annual*Math.pow(1+inc,y)+(y===0?v(i,'impl'):0);years.push(c);tot+=c;}
      var firstSw=users*v(i,'peruser')+v(i,'platform');
      return {i:i,used:annual>0||v(i,'impl')>0,years:years,tot:tot,users:users,impl:v(i,'impl'),firstSw:firstSw,inc:v(i,'inc')};
    });
    var foot=document.getElementById('tco-foot');foot.innerHTML='';
    for(var y=0;y<5;y++){var tr=document.createElement('tr');tr.innerHTML='<td>Year '+(y+1)+(y===0?' (incl. implementation)':'')+'</td>'+res.map(function(r){return '<td>'+(r.used?$(r.years[y]):'')+'</td>';}).join('');foot.appendChild(tr);}
    var used=res.filter(function(r){return r.used;});
    var min=used.length?Math.min.apply(null,used.map(function(r){return r.tot;})):0;
    var t=document.createElement('tr');t.innerHTML='<td>Five-year total</td>'+res.map(function(r){return '<td class="'+(r.used&&r.tot===min&&used.length>1?'best':'')+'">'+(r.used?$(r.tot):'')+'</td>';}).join('');foot.appendChild(t);
    var u=document.createElement('tr');u.innerHTML='<td>Five-year cost per user</td>'+res.map(function(r){return '<td>'+(r.used&&r.users?$(r.tot/r.users):'')+'</td>';}).join('');foot.appendChild(u);
    var L=[];
    if(used.length>1){var lo=used.reduce(function(a,b){return a.tot<=b.tot?a:b;});used.forEach(function(r){if(r!==lo&&lo.tot>0){var gap=r.tot-lo.tot;L.push(nm(r.i)+' costs '+$(gap)+' ('+Math.round(gap/lo.tot*100)+'%) more over five years than '+nm(lo.i)+'. Put the gap to them and ask what the extra buys.');}});}
    used.forEach(function(r){
      if(r.firstSw>0&&r.impl>=2*r.firstSw)L.push(nm(r.i)+': implementation is '+(r.impl/r.firstSw).toFixed(1)+'x first-year software. Ask for a fixed or capped fee paid against accepted milestones, with 10 to 15% held back until go-live.');
      if(r.inc>=5)L.push(nm(r.i)+': a '+r.inc+'% annual increase compounds. Ask for renewal caps for years two to five written into the order form.');
      if(r.inc===0)L.push(nm(r.i)+': 0% increase assumed. Confirm the renewal cap in writing, since uncapped renewals are where five-year costs drift.');
    });
    var ul=document.getElementById('tco-levers');ul.innerHTML=L.length?L.map(function(x){return '<li>'+x.replace(/</g,'&lt;')+'</li>';}).join(''):'<li>Enter at least one finalist to see negotiation points.</li>';
  }
  document.getElementById('tco').addEventListener('input',calc);calc();
})();
</script>"""

page("/tco-calculator/", "ERP 5-Year TCO Calculator: Compare Finalists | Lancaster & Main",
     "Free ERP five-year total cost of ownership calculator. Compare up to three finalists on subscription, implementation, recurring costs and renewal increases.",
     f"""
<section class="hero"><div class="wrap narrow">
  <div class="eyebrow">Free tool</div>
  <h1>ERP 5-year TCO calculator</h1>
  <p class="lede">Compare up to three finalists on the same five-year footing. Negotiation points update as you type. Nothing you enter leaves your browser.</p>
</div></section>
<section class="white"><div class="wrap">
  <div class="card calc" id="tco">
    <table>
      <thead><tr id="tco-names"><th>Cost input</th></tr></thead>
      <tbody id="tco-body"></tbody>
      <tfoot id="tco-foot"></tfoot>
    </table>
    <p class="note" style="margin-top:12px">Assumes renewal increases apply to all recurring costs from year two. Implementation is counted in year one.</p>
  </div>
  <div class="two" style="margin-top:40px">
    <div><h2>Negotiation points</h2><ul class="levers" id="tco-levers"></ul></div>
    <div>
      <h2>How to compare ERP costs</h2>
      {steps_html([
        ("Price the users you will license", "Price year one on licensed users by role, not the vendor's starter bundle. A low per-user price on the wrong user count is not a low price."),
        ("Take implementation from the SOW", "Use the implementation partner's statement of work, not the software vendor's estimate. Implementation often runs two or more times first-year software."),
        ("Count every recurring cost", "Support tiers, add-on modules, integrations and hosting all renew. Leave one out and the cheaper finalist can become the expensive one by year three."),
        ("Check the renewal increase", "A higher annual increase compounds every year. Ask for renewal caps for years two to five written into the order form, not just quoted."),
        ("Compare on the same footing", "Line every finalist up over the same five years with the same assumptions. That five-year number, not the first-year quote, is the one to negotiate from."),
      ])}
    </div>
  </div>
  {tool_cta("ERP Selection Hub runs this comparison inside a full selection, tied to your requirements and demo evidence. Book a working session to review your numbers.", btn="/contact/", label="Book a 30-minute strategy call")}
</div></section>
{CALC_JS}
{CTA}""")

# 404, robots, sitemap, CNAME
page("/404/", "Page not found | Lancaster & Main", "Page not found.", """
<section class="hero"><div class="wrap narrow center"><h1>Page not found.</h1><p class="lede">That page doesn't exist.</p><a class="btn" href="/">Go to the homepage</a></div></section>""", noindex=True)
(ROOT / "404.html").write_text((ROOT / "404" / "index.html").read_text())
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = ["/", "/services/", "/erp-selection-hub/", "/free-tools/", "/tco-calculator/", "/erp-checklist/", "/erp-rfp-guide/", "/erp-demo-scoring/", "/about/", "/contact/", "/privacy-policy/"]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                  + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-24</lastmod></url>\n" for u in urls) + "</urlset>\n")
(ROOT / "CNAME").write_text("lancasterandmain.com")
print("built")
