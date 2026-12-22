#!/usr/bin/env python3
"""Builds the static pages for Chatham Remodeling Pros from shared partials."""
import json, os

OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://frcb21.github.io/chatham-remodeling-pros/"
SITE = "Chatham Remodeling Pros"

NAV = [
    ("index.html", "Home"),
    ("kitchen-remodeling.html", "Kitchens"),
    ("bathroom-remodeling.html", "Bathrooms"),
    ("basement-finishing.html", "Basements"),
    ("decks-and-additions.html", "Decks &amp; Additions"),
    ("cost-guide.html", "Cost Guide"),
    ("service-areas.html", "Service Areas"),
]

PHONE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'

def phone_slot():
    return ('<span class="phone-slot" data-phone-slot>' + PHONE_ICON +
            '<span data-phone-label>Prefer to call? <a href="free-estimate.html">Request your estimate online</a></span></span>')

def header(current):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == current else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    cta_cur = ' aria-current="page"' if current == "free-estimate.html" else ""
    items.append(f'<li><a class="nav-cta" href="free-estimate.html"{cta_cur}>Free Estimate</a></li>')
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="{SITE} home">
      <img src="assets/img/favicon.svg" alt="" width="36" height="36">
      <span>Chatham <b>Remodeling</b> Pros</span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav class="site-nav" id="site-nav" aria-label="Main navigation">
      <ul>
        {"".join(items)}
      </ul>
    </nav>
  </div>
</header>'''

FOOTER = f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h2>Chatham Remodeling Pros</h2>
        <p>A local homeowner project-matching and free estimate service for Chatham, Springfield, and Sangamon County, Illinois.</p>
        {phone_slot()}
      </div>
      <div>
        <h2>Remodeling Services</h2>
        <ul>
          <li><a href="kitchen-remodeling.html">Kitchen Remodeling</a></li>
          <li><a href="bathroom-remodeling.html">Bathroom Remodeling</a></li>
          <li><a href="basement-finishing.html">Basement Finishing</a></li>
          <li><a href="decks-and-additions.html">Decks, Porches &amp; Additions</a></li>
          <li><a href="cost-guide.html">Remodeling Cost Guide</a></li>
        </ul>
      </div>
      <div>
        <h2>Homeowners</h2>
        <ul>
          <li><a href="free-estimate.html">Get a Free Estimate</a></li>
          <li><a href="service-areas.html">Service Areas</a></li>
          <li><a href="index.html#how-it-works">How Matching Works</a></li>
          <li><a href="index.html#faq">FAQ</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-note">
      <p><strong>How this site works:</strong> Chatham Remodeling Pros is a referral and project-matching service. We are not a remodeling contractor and we do not perform construction work. Estimate requests submitted here may be shared with an independent local remodeling contractor who serves your area, and that contractor is responsible for its own estimates, pricing, permits, and work.</p>
      <p>Cost figures on this site are typical local planning estimates gathered from published Springfield and Illinois cost guides, not quotes. Always confirm permit requirements with the Village of Chatham, the City of Springfield, or your local building office, and ask any contractor for proof of insurance and local registration before hiring.</p>
      <p>&copy; <span data-year>2026</span> Chatham Remodeling Pros. Serving Chatham, Springfield, Rochester, Sherman, Auburn, and Sangamon County, IL.</p>
    </div>
  </div>
</footer>'''

AREAS = ["Chatham, IL", "Springfield, IL", "Rochester, IL", "Sherman, IL", "Auburn, IL", "Sangamon County, IL"]

def jsonld(page_url, service_name, service_desc, faqs=None, crumbs=None):
    graph = [
        {
            "@type": "HomeAndConstructionBusiness",
            "@id": BASE + "#business",
            "name": SITE,
            "url": BASE,
            "description": "Local homeowner project-matching and free estimate service connecting Chatham and Springfield, IL homeowners with independent local remodeling contractors.",
            "areaServed": [{"@type": "City", "name": a} if "County" not in a else {"@type": "AdministrativeArea", "name": a} for a in AREAS],
        },
        {
            "@type": "Service",
            "@id": page_url + "#service",
            "name": service_name,
            "serviceType": service_name,
            "description": service_desc,
            "url": page_url,
            "provider": {"@id": BASE + "#business"},
            "areaServed": [{"@type": "City", "name": a} if "County" not in a else {"@type": "AdministrativeArea", "name": a} for a in AREAS],
        },
    ]
    if crumbs:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + ("" if h == "index.html" else h)}
                for i, (h, n) in enumerate(crumbs)
            ],
        })
    if faqs:
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1)

def faq_html(faqs):
    out = []
    for q, a in faqs:
        out.append(f"<details><summary>{q}</summary><p>{a}</p></details>")
    return '<div class="faq">\n' + "\n".join(out) + "\n</div>"

def form(fid, compact=False, heading="Get Your Free Estimate", sub="Tell us about your project. It takes about a minute."):
    p = fid + "-"
    proj_opts = ["Kitchen remodel", "Bathroom remodel", "Basement finishing", "Deck or porch", "Home addition", "General remodeling or other"]
    town_opts = ["Chatham", "Springfield", "Rochester", "Sherman", "Auburn", "Other Sangamon County area"]
    def opts(lst):
        return '<option value="">Choose one</option>' + "".join(f"<option>{o}</option>" for o in lst)
    timeline = "" if compact else f'''
        <div class="field">
          <label for="{p}timeline">Rough timeline</label>
          <select id="{p}timeline" name="timeline">
            <option value="">Choose one</option>
            <option>As soon as possible</option>
            <option>Within 1 to 3 months</option>
            <option>3 to 6 months</option>
            <option>Just planning and budgeting</option>
          </select>
        </div>'''
    budget = "" if compact else f'''
        <div class="field">
          <label for="{p}budget">Budget range</label>
          <select id="{p}budget" name="budget">
            <option value="">Choose one</option>
            <option>Under $10,000</option>
            <option>$10,000 to $25,000</option>
            <option>$25,000 to $50,000</option>
            <option>$50,000 to $100,000</option>
            <option>Over $100,000</option>
            <option>Not sure yet</option>
          </select>
        </div>'''
    zipf = "" if compact else f'''
        <div class="field">
          <label for="{p}zip">ZIP code</label>
          <input id="{p}zip" name="zip" type="text" inputmode="numeric" autocomplete="postal-code" maxlength="5" placeholder="62629">
          <span class="err">Enter a 5-digit ZIP code.</span>
        </div>'''
    notes = "" if compact else f'''
        <div class="field full">
          <label for="{p}notes">Project notes</label>
          <textarea id="{p}notes" name="project_notes" placeholder="Size of the space, what you want changed, anything we should know."></textarea>
        </div>'''
    return f'''<div class="form-card" id="{fid}">
      <h2>{heading}</h2>
      <p class="note">{sub}</p>
      <form data-estimate-form novalidate aria-describedby="{p}status">
        <div class="form-grid two">
          <div class="field">
            <label for="{p}project">Project type <span class="req" aria-hidden="true">*</span></label>
            <select id="{p}project" name="project_type" required>
              {opts(proj_opts)}
            </select>
            <span class="err">Please choose a project type.</span>
          </div>
          <div class="field">
            <label for="{p}town">Town <span class="req" aria-hidden="true">*</span></label>
            <select id="{p}town" name="town" required>
              {opts(town_opts)}
            </select>
            <span class="err">Please choose your town.</span>
          </div>{zipf}{timeline}{budget}
          <div class="field full">
            <label for="{p}name">Your name <span class="req" aria-hidden="true">*</span></label>
            <input id="{p}name" name="name" type="text" autocomplete="name" required>
            <span class="err">Please enter your name.</span>
          </div>
          <div class="field">
            <label for="{p}phone">Phone <span class="req" aria-hidden="true">*</span></label>
            <input id="{p}phone" name="phone" type="tel" autocomplete="tel" required placeholder="(217) 555-0100">
            <span class="err">Please enter a 10-digit phone number.</span>
          </div>
          <div class="field">
            <label for="{p}email">Email <span class="req" aria-hidden="true">*</span></label>
            <input id="{p}email" name="email" type="email" autocomplete="email" required>
            <span class="err">Please enter a valid email address.</span>
          </div>{notes}
        </div>
        <div class="hp" aria-hidden="true"><label for="{p}gotcha">Leave this empty</label><input id="{p}gotcha" type="text" name="_gotcha" tabindex="-1" autocomplete="off"></div>
        <input type="hidden" name="_subject" value="New estimate request from Chatham Remodeling Pros">
        <button class="btn btn-block" type="submit" style="margin-top:1rem">Request My Free Estimate</button>
        <div class="form-status" id="{p}status" role="alert"></div>
        <p class="form-privacy">Free and no obligation. By submitting, you agree that your request may be shared with an independent local remodeling contractor who serves your area so they can contact you about an estimate.</p>
      </form>
      <div class="form-success" role="status">
        <div class="check"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></div>
        <h3>Thank you! Your request was received.</h3>
        <p>We will review your project details and follow up using the contact information you provided. There is no obligation to hire anyone.</p>
      </div>
    </div>'''

def page(filename, title, desc, body, service_name, service_desc, faqs=None, crumbs=None, extra_js=""):
    url = BASE + ("" if filename == "index.html" else filename)
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#2b3036">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/styles.css">
<script type="application/ld+json">
{jsonld(url, service_name, service_desc, faqs, crumbs)}
</script>
</head>
<body>
{header(filename)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="assets/js/config.js" defer></script>
<script src="assets/js/main.js" defer></script>{extra_js}
</body>
</html>
'''
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(html)

def crumbs_html(items):
    parts = []
    for i, (h, n) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<span aria-current="page">{n}</span>')
        else:
            parts.append(f'<a href="{h}">{n}</a>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb">' + " / ".join(parts) + "</nav>"

def page_hero(items, h1, intro):
    return f'''<div class="page-hero">
  <div class="container">
    {crumbs_html(items)}
    <h1>{h1}</h1>
    <p>{intro}</p>
  </div>
</div>'''

def cta_band(text="Tell us about your project and get matched with a local remodeling contractor for a free estimate."):
    return f'''<section>
  <div class="container">
    <div class="cta-band">
      <div>
        <h2>Ready to plan your remodel?</h2>
        <p>{text}</p>
      </div>
      <a class="btn" href="free-estimate.html">Get My Free Estimate</a>
    </div>
  </div>
</section>'''

ICONS = {
 "kitchen": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="7" rx="1"/><rect x="3" y="13" width="18" height="8" rx="1"/><path d="M7 6.5h2M7 17h2M15 17h2"/></svg>',
 "bath": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16v3a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M6 12V5a2 2 0 0 1 4 0"/><path d="M7 19l-1 2M17 19l1 2"/></svg>',
 "basement": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M5 15h14M9 15v5M15 15v5"/></svg>',
 "deck": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9h18M3 13h18M3 17h18"/><path d="M6 5v16M18 5v16M12 9v12"/></svg>',
}

# ---------------------------------------------------------------- HOME
HOME_FAQ = [
 ("Is Chatham Remodeling Pros a remodeling contractor?",
  "No. Chatham Remodeling Pros is a local project-matching and free estimate service. When you send a request, it may be shared with an independent local remodeling contractor who serves your area, and that contractor handles the estimate and the work."),
 ("Does it cost anything to request an estimate?",
  "No. Requesting an estimate through this site is free, and you are never obligated to hire anyone."),
 ("Why start an indoor remodel in winter?",
  "Kitchen, bathroom, and basement projects happen indoors, so cold weather usually does not slow them down. Many contractors have more openings in the winter months than during the busy spring and summer building season, which can make scheduling easier."),
 ("Do I need a permit to remodel in Chatham or Springfield?",
  "It depends on the project. The Village of Chatham says permits may be required for remodeling, additions, and basement finishing. In Springfield, structural changes, new decks, and kitchen or bath remodels that move plumbing or electrical often need a permit. Check with your local building office before work starts."),
 ("Which areas do you cover?",
  "Chatham, Springfield, Rochester, Sherman, Auburn, and surrounding Sangamon County communities."),
 ("How do I know if a contractor is right for me?",
  "Ask for proof of liability insurance, confirm any local contractor registration your town requires, ask for references from recent local jobs, and get the scope, materials, timeline, and payment schedule in writing."),
]

home_body = f'''<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">Chatham &amp; Springfield, IL</span>
      <h1>Get matched with a vetted local remodeling contractor in Chatham &amp; Springfield, IL</h1>
      <p class="lead">Chatham Remodeling Pros is a free estimate and project-matching service for local homeowners. Tell us about your kitchen, bathroom, basement, deck, or addition, and we help connect you with an independent local remodeling contractor for a free estimate.</p>
      <ul class="hero-points">
        <li>Free, no-obligation estimate requests</li>
        <li>Kitchens, bathrooms, basements, decks, and additions</li>
        <li>Serving Chatham, Springfield, Rochester, Sherman, Auburn, and Sangamon County</li>
      </ul>
      <img class="hero-art" src="assets/img/hero.svg" alt="" width="640" height="480" decoding="async">
    </div>
    {form("hero-form", compact=True, heading="Request a Free Estimate", sub="Tell us what you are planning. It takes about a minute.")}
  </div>
</section>

<section class="section-alt" id="winter">
  <div class="container two-col even">
    <div>
      <span class="eyebrow">Winter indoor remodeling</span>
      <h2>Winter is a smart time to plan indoor remodeling</h2>
      <p>Outdoor projects slow down when the ground freezes, but kitchens, bathrooms, and basements are indoor jobs. Planning them in winter has a few practical advantages for Central Illinois homeowners:</p>
      <ul class="checklist">
        <li>Contractors often have more openings between the busy spring and summer seasons.</li>
        <li>Design choices, cabinet and fixture selections, and permits can be handled now so work starts sooner.</li>
        <li>Basement finishing is a comfortable indoor project during cold months.</li>
        <li>A winter plan puts you ahead for spring deck and addition builds.</li>
      </ul>
      <div class="btn-row"><a class="btn" href="free-estimate.html">Plan My Winter Remodel</a></div>
    </div>
    <div class="card">
      <h3>Winter planning checklist</h3>
      <ul class="checklist">
        <li>Write down what bothers you about the current space.</li>
        <li>Set a rough budget range, plus 10 to 15 percent for surprises.</li>
        <li>Collect photos and measurements of the room.</li>
        <li>Decide whether the layout needs to change.</li>
        <li>Check permit requirements with your village or city.</li>
        <li>Ask for written, itemized estimates.</li>
      </ul>
    </div>
  </div>
</section>

<section id="services">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Remodeling services</span>
      <h2>Remodeling projects we help match in Chatham and Springfield</h2>
      <p>Explore typical scopes, budget ranges, and planning tips for each type of project.</p>
    </div>
    <div class="grid grid-2 grid-4">
      <article class="card"><div class="icon">{ICONS["kitchen"]}</div><h3><a href="kitchen-remodeling.html">Kitchen Remodeling</a></h3><p>Cabinets, islands, countertops, flooring, lighting, and layout changes.</p><a class="more" href="kitchen-remodeling.html">Kitchen remodeling details</a></article>
      <article class="card"><div class="icon">{ICONS["bath"]}</div><h3><a href="bathroom-remodeling.html">Bathroom Remodeling</a></h3><p>Walk-in showers, tile, vanities, tubs, and master or guest bath updates.</p><a class="more" href="bathroom-remodeling.html">Bathroom remodeling details</a></article>
      <article class="card"><div class="icon">{ICONS["basement"]}</div><h3><a href="basement-finishing.html">Basement Finishing</a></h3><p>Rec rooms, home offices, guest suites, wet bars, egress windows, and flooring.</p><a class="more" href="basement-finishing.html">Basement finishing details</a></article>
      <article class="card"><div class="icon">{ICONS["deck"]}</div><h3><a href="decks-and-additions.html">Decks &amp; Additions</a></h3><p>Composite and wood decks, porches, and room additions planned for spring.</p><a class="more" href="decks-and-additions.html">Decks and additions details</a></article>
    </div>
  </div>
</section>

<section class="section-alt" id="how-it-works">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">How it works</span>
      <h2>3 steps to your free remodeling estimate</h2>
    </div>
    <ol class="steps">
      <li><h3>Tell us about your project</h3><p>Fill out the short estimate form with your project type, town, timeline, and contact details.</p></li>
      <li><h3>We review and match</h3><p>Your request is reviewed and may be shared with an independent local remodeling contractor who handles that type of work in your area.</p></li>
      <li><h3>Get your free estimate</h3><p>The contractor contacts you to talk through the scope and schedule a free estimate. You decide whether to move forward.</p></li>
    </ol>
  </div>
</section>

<section>
  <div class="container two-col">
    <div>
      <span class="eyebrow">Budgeting</span>
      <h2>What does remodeling cost in Chatham and Springfield?</h2>
      <p>Knowing a realistic range before you start helps you plan and compare estimates. Our 2026 to 2027 cost guide pulls together typical Springfield-area planning ranges for kitchens, bathrooms, basements, decks, and additions, plus what pushes prices up or down.</p>
      <div class="table-wrap">
        <table>
          <caption>Typical Springfield-area planning ranges</caption>
          <thead><tr><th scope="col">Project</th><th scope="col">Typical range</th></tr></thead>
          <tbody>
            <tr><td>Kitchen remodel</td><td>$11,300 to $43,000</td></tr>
            <tr><td>Bathroom remodel</td><td>$7,200 to $41,900</td></tr>
            <tr><td>Basement finishing</td><td>$37 to $68 per sq ft</td></tr>
            <tr><td>Deck (installed)</td><td>$15 to $60 per sq ft</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note" style="margin-top:.6rem">Planning estimates only, not quotes. See the <a href="cost-guide.html">full cost guide</a> for budget tiers and sources.</p>
    </div>
    <div class="card">
      <h3>Before you hire a contractor</h3>
      <ul class="checklist">
        <li>Ask for proof of liability insurance.</li>
        <li>Confirm any local contractor registration your town requires.</li>
        <li>Ask who pulls the permit.</li>
        <li>Get an itemized written estimate.</li>
        <li>Ask for references from recent local projects.</li>
        <li>Agree on a payment schedule tied to progress.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section-dark" id="areas">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">Service area</span>
      <h2>Serving homeowners across Sangamon County</h2>
      <p>Estimate requests are welcome from homeowners in these communities and nearby areas.</p>
    </div>
    <div class="grid grid-3">
      <div><h3>Chatham</h3><p>ZIP 62629, including neighborhoods throughout the Village of Chatham.</p></div>
      <div><h3>Springfield</h3><p>Including west and southwest Springfield, ZIPs 62704 and 62711.</p></div>
      <div><h3>Rochester, Sherman &amp; Auburn</h3><p>Plus other Sangamon County communities nearby.</p></div>
    </div>
    <div class="btn-row"><a class="btn btn-outline" href="service-areas.html">See All Service Areas</a></div>
  </div>
</section>

<section id="faq">
  <div class="container" style="max-width:860px">
    <div class="section-head">
      <span class="eyebrow">FAQ</span>
      <h2>Common questions from local homeowners</h2>
    </div>
    {faq_html(HOME_FAQ)}
  </div>
</section>
{cta_band()}'''

page("index.html",
     "Chatham &amp; Springfield IL Remodeling | Free Estimate Matching",
     "Get matched with a local remodeling contractor in Chatham and Springfield, IL for a free estimate on kitchens, bathrooms, basements, decks, and additions.",
     home_body,
     "Home remodeling project matching and free estimates",
     "Free estimate and project-matching service for kitchen, bathroom, basement, deck, and addition remodeling in Chatham and Springfield, Illinois.",
     faqs=HOME_FAQ)

if __name__ == "__main__":
    print("home ok")
