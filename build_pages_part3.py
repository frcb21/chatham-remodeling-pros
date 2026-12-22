#!/usr/bin/env python3
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages_part1 import *  # noqa

# ------------------------------------------------------------- COST GUIDE
COST_FAQ = [
 ("How accurate are these remodeling cost ranges?",
  "They are typical planning estimates based on published Springfield and Illinois cost guides. Your actual price depends on the size of the space, materials, layout changes, hidden damage, and the contractor. Use them to set a budget, then get written estimates."),
 ("How much contingency should I budget?",
  "Many homeowners set aside an extra 10 to 20 percent for surprises such as hidden water damage, outdated wiring, or material price changes."),
 ("Does remodeling in winter cost less?",
  "Not necessarily. Prices depend mostly on scope and materials. The winter advantage is usually scheduling: contractors often have more openings, which can make it easier to book the project and start sooner."),
]
crumbs = [("index.html", "Home"), ("cost-guide.html", "Cost Guide")]
cost_body = page_hero(crumbs, "2026 to 2027 Chatham &amp; Springfield Remodeling Cost Guide",
  "Typical local planning ranges for kitchens, bathrooms, basements, decks, and additions, what drives prices up or down, permit notes, and a quick budget estimator.") + f'''
<section>
  <div class="container">
    <div class="section-head">
      <h2>Remodeling cost comparison</h2>
      <p>These figures are typical local planning estimates for the Springfield and Chatham area, gathered from published cost guides. They are not quotes.</p>
    </div>
    <div class="table-wrap">
      <table>
        <caption>Typical remodeling costs in Chatham and Springfield, IL (planning estimates)</caption>
        <thead><tr><th scope="col">Project</th><th scope="col">Lower budget</th><th scope="col">Mid-range</th><th scope="col">Higher end</th></tr></thead>
        <tbody>
          <tr><td><a href="kitchen-remodeling.html">Kitchen remodel</a></td><td>$11,300 to $16,400 (small or basic)</td><td>$22,500 to $32,700 (mid-level)</td><td>$28,600 to $43,000 (large or major)</td></tr>
          <tr><td><a href="bathroom-remodeling.html">Bathroom remodel</a></td><td>$2,500 to $6,400 (partial update)</td><td>$14,300 to $30,700 (mid-level)</td><td>$19,400 to $41,900 (large or major)</td></tr>
          <tr><td><a href="basement-finishing.html">Basement finishing</a></td><td>$37 to $48 per sq ft</td><td>$48 to $58 per sq ft</td><td>$58 to $68 per sq ft (with bath or wet bar)</td></tr>
          <tr><td><a href="decks-and-additions.html">Deck</a></td><td>$15 to $25 per sq ft (pressure-treated)</td><td>$28 to $45 per sq ft (composite)</td><td>$45 to $60+ per sq ft (premium PVC)</td></tr>
          <tr><td><a href="decks-and-additions.html">Room addition</a></td><td colspan="3">About $140 to $270 per sq ft for a mid-range finished addition in the Springfield capital region</td></tr>
        </tbody>
      </table>
    </div>
    <p class="note" style="margin-top:.8rem">Sources: HomeBlue Springfield kitchen, bathroom, and basement cost guides; JDB Home Solutions Springfield deck cost guide; Home Addition Cost Calculator and BuildCost Illinois addition guides (2026). Basement tier splits divide the published $37 to $68 per sq ft range for planning purposes.</p>
  </div>
</section>

<section class="section-alt" id="estimator-section">
  <div class="container two-col even">
    <div>
      <span class="eyebrow">Quick budget estimator</span>
      <h2>Estimate your remodeling budget in seconds</h2>
      <p>Choose a project, a finish level, and a size to see a typical local planning range. Then request free estimates to get real numbers for your home.</p>
      <ul class="checklist">
        <li>Based on the published Springfield-area ranges in the table above.</li>
        <li>Useful for setting a budget before you talk to contractors.</li>
        <li>Does not replace a written, on-site estimate.</li>
      </ul>
    </div>
    <form class="estimator" id="estimator" aria-labelledby="estimator-title">
      <h3 id="estimator-title">Budget estimator</h3>
      <div class="form-grid">
        <div class="field">
          <label for="est-project">Project</label>
          <select id="est-project">
            <option value="kitchen">Kitchen remodel</option>
            <option value="bathroom">Bathroom remodel</option>
            <option value="basement">Basement finishing</option>
            <option value="deck">Deck</option>
            <option value="addition">Room addition</option>
          </select>
        </div>
        <div class="field">
          <label for="est-tier">Finish level</label>
          <select id="est-tier">
            <option value="basic" data-default="Basic">Basic</option>
            <option value="mid" data-default="Mid-range" selected>Mid-range</option>
            <option value="high" data-default="High-end">High-end</option>
          </select>
        </div>
        <div class="field" id="est-size-wrap" hidden>
          <label for="est-size">Approximate size</label>
          <div class="range-row">
            <input type="range" id="est-size" min="100" max="1500" step="20" value="800">
            <output id="est-size-out" for="est-size">800 sq ft</output>
          </div>
        </div>
      </div>
      <div class="estimate-result" aria-live="polite">
        <span>Typical planning range</span>
        <span class="amount" id="est-amount">$0 to $0</span>
        <p id="est-detail"></p>
        <p id="est-extra" hidden></p>
      </div>
      <a class="btn btn-block" href="free-estimate.html" style="margin-top:1rem">Get a Real Estimate</a>
    </form>
  </div>
</section>

<section>
  <div class="container two-col even">
    <div>
      <h2>What drives remodeling prices up</h2>
      <ul class="checklist">
        <li>Moving walls, plumbing, gas lines, or electrical.</li>
        <li>Custom cabinets, premium stone or quartz, and designer fixtures.</li>
        <li>Adding a bathroom, kitchen, or wet bar to a basement.</li>
        <li>Hidden problems like water damage, mold, or outdated wiring.</li>
        <li>Structural work, egress windows, or foundation changes.</li>
        <li>Second-story additions or complex rooflines.</li>
      </ul>
    </div>
    <div>
      <h2>What helps keep costs down</h2>
      <ul class="checklist">
        <li>Keeping the existing layout and fixture locations.</li>
        <li>Refacing or painting cabinets instead of replacing them.</li>
        <li>Choosing stock or semi-custom cabinets and mid-range finishes.</li>
        <li>Doing prep work yourself, such as clearing the space.</li>
        <li>Finalizing selections before work starts to avoid change orders.</li>
        <li>Comparing itemized written estimates with the same scope.</li>
      </ul>
    </div>
  </div>
</section>

<section class="section-alt" id="permits">
  <div class="container">
    <div class="section-head">
      <h2>Permit notes for Chatham and Springfield</h2>
      <p>Permit rules depend on the project and location. Always confirm with the office that covers your address before work begins.</p>
    </div>
    <div class="grid grid-2">
      <div class="card">
        <h3>Village of Chatham</h3>
        <p>The Village of Chatham says permits may be required for new construction, remodeling, additions, fences, garages, and other improvements. Its building permit page lists applications for new construction, additions, residential remodeling, and basement finishing, and notes contractor registration requirements, plan review, and inspections.</p>
        <p>Details: <a href="https://chathamil.gov/services/building-permits-and-zoning" rel="noopener">Village of Chatham Building Permits &amp; Zoning</a>.</p>
      </div>
      <div class="card">
        <h3>City of Springfield</h3>
        <p>Springfield building permits for private work are handled by the Building and Zoning division in the Office of Public Works. Structural alterations, foundations, and decks generally need permits, and kitchen or bath remodels that move walls, plumbing, or electrical will most likely need one. Electrical and mechanical contractors working in the city must be registered.</p>
        <p>Ask your contractor who will pull the permit and schedule inspections.</p>
      </div>
    </div>
  </div>
</section>

<section id="faq">
  <div class="container" style="max-width:860px">
    <div class="section-head"><span class="eyebrow">FAQ</span><h2>Remodeling cost questions</h2></div>
    {faq_html(COST_FAQ)}
  </div>
</section>
{cta_band()}'''
page("cost-guide.html",
 "2026 Remodeling Cost Guide for Chatham &amp; Springfield, IL",
 "2026 to 2027 remodeling cost guide for Chatham and Springfield, IL. Compare typical kitchen, bathroom, basement, deck, and addition costs, plus permits and a budget estimator.",
 cost_body, "Remodeling cost estimates",
 "Remodeling cost guidance and free estimate matching for homeowners in Chatham and Springfield, Illinois.",
 faqs=COST_FAQ, crumbs=crumbs, extra_js='\n<script src="assets/js/estimator.js" defer></script>')

# ------------------------------------------------------------- SERVICE AREAS
AREA_FAQ = [
 ("Do you cover areas outside these towns?",
  "Requests from other Sangamon County communities are welcome. Include your town and ZIP code on the estimate form so your request can be matched with a contractor who serves your area."),
 ("Does the estimate cost more depending on my town?",
  "Requesting an estimate through this site is free everywhere we cover. Contractor pricing depends on the project itself, not on using this site."),
]
crumbs = [("index.html", "Home"), ("service-areas.html", "Service Areas")]
areas = [
 ("Chatham", "ZIP 62629", "chatham", "Chatham is our home base. Homeowners throughout the Village of Chatham request estimates for kitchen and bathroom remodels, basement finishing, decks, and additions. The Village handles building permits for remodeling, additions, and basement finishing, so check requirements before work begins."),
 ("Springfield", "ZIPs 62704 and 62711, plus other Springfield neighborhoods", "springfield", "Springfield is the largest city in the area, with housing that ranges from older in-town homes to newer subdivisions on the west and southwest sides. Common projects include updating dated kitchens and baths, finishing basements, and adding decks. Permits for private work go through the city's Building and Zoning division."),
 ("Rochester", "East of Springfield", "rochester", "Rochester homeowners often plan basement finishing, kitchen updates, and outdoor living projects. Send your project details and we will help match you with a local remodeling contractor who serves Rochester."),
 ("Sherman", "North of Springfield", "sherman", "Sherman homeowners can request free estimates for indoor winter remodels such as kitchens, bathrooms, and basements, as well as spring deck and addition projects."),
 ("Auburn", "Southwest Sangamon County", "auburn", "Auburn and nearby southwest Sangamon County homeowners can use the same free estimate request for remodeling, basement, deck, and addition projects."),
 ("Sangamon County", "Surrounding communities", "sangamon-county", "We also welcome requests from other Sangamon County communities. Include your town and ZIP code so your request can be routed appropriately."),
]
cards = "\n".join(f'''      <article class="card area-card" id="{aid}">
        <h3>{name}</h3>
        <p class="zip">{sub}</p>
        <p>{txt}</p>
        <a class="more" href="free-estimate.html">Request a free estimate in {name}</a>
      </article>''' for name, sub, aid, txt in areas)
areas_body = page_hero(crumbs, "Remodeling Service Areas in Sangamon County, IL",
  "Free remodeling estimate matching for homeowners in Chatham, Springfield, Rochester, Sherman, Auburn, and surrounding Sangamon County communities.") + f'''
<section>
  <div class="container">
    <div class="grid grid-2 grid-3">
{cards}
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container two-col even">
    <div>
      <h2>Popular projects by season</h2>
      <ul class="checklist">
        <li><strong>Winter:</strong> kitchen, bathroom, and basement remodels, plus planning and permits for spring work.</li>
        <li><strong>Spring:</strong> deck builds, porches, and addition starts.</li>
        <li><strong>Summer and fall:</strong> outdoor projects and finishing touches before winter.</li>
      </ul>
      <p>See typical local pricing in our <a href="cost-guide.html">remodeling cost guide</a>.</p>
    </div>
    <div>
      <h2>Services available in every area</h2>
      <ul class="checklist">
        <li><a href="kitchen-remodeling.html">Kitchen remodeling</a></li>
        <li><a href="bathroom-remodeling.html">Bathroom remodeling</a></li>
        <li><a href="basement-finishing.html">Basement finishing</a></li>
        <li><a href="decks-and-additions.html">Decks, porches, and home additions</a></li>
      </ul>
    </div>
  </div>
</section>

<section id="faq">
  <div class="container" style="max-width:860px">
    <div class="section-head"><span class="eyebrow">FAQ</span><h2>Service area questions</h2></div>
    {faq_html(AREA_FAQ)}
  </div>
</section>
{cta_band()}'''
page("service-areas.html",
 "Remodeling Service Areas: Chatham, Springfield &amp; Sangamon County IL",
 "Free remodeling estimate matching for homeowners in Chatham 62629, Springfield 62704 and 62711, Rochester, Sherman, Auburn, and Sangamon County, Illinois.",
 areas_body, "Remodeling project matching across Sangamon County",
 "Free remodeling estimate and project matching for Chatham, Springfield, Rochester, Sherman, Auburn, and Sangamon County, Illinois.",
 faqs=AREA_FAQ, crumbs=crumbs)

# ------------------------------------------------------------- FREE ESTIMATE
crumbs = [("index.html", "Home"), ("free-estimate.html", "Free Estimate")]
est_body = page_hero(crumbs, "Request Your Free Remodeling Estimate",
  "Tell us about your project in Chatham, Springfield, or nearby Sangamon County. We help match homeowners with an independent local remodeling contractor for a free estimate.") + f'''
<section>
  <div class="container two-col">
    <div>
      {form("estimate-form", compact=False, heading="Project Estimate Request", sub="Fields marked * are required.")}
    </div>
    <aside>
      <h2>What happens next</h2>
      <ol class="steps" style="grid-template-columns:1fr">
        <li><h3>We review your request</h3><p>Your project details help identify the right type of local contractor.</p></li>
        <li><h3>We match your project</h3><p>Your request may be shared with an independent local remodeling contractor who serves your area.</p></li>
        <li><h3>You get a free estimate</h3><p>The contractor contacts you to discuss the scope and schedule an estimate. No obligation.</p></li>
      </ol>
      <div style="margin-top:1.2rem">{phone_slot()}</div>
      <div class="card" style="margin-top:1.2rem">
        <h3>Helpful to include</h3>
        <ul class="checklist">
          <li>Project type and rooms involved</li>
          <li>Approximate size of the space</li>
          <li>Your ideal timeline</li>
          <li>Budget range, if you have one</li>
        </ul>
      </div>
    </aside>
  </div>
</section>'''
page("free-estimate.html",
 "Free Remodeling Estimate in Chatham &amp; Springfield, IL",
 "Request a free remodeling estimate in Chatham, Springfield, or Sangamon County, IL. Share your kitchen, bathroom, basement, deck, or addition project and get matched locally.",
 est_body, "Free remodeling estimates",
 "Free remodeling estimate requests and project matching for homeowners in Chatham and Springfield, Illinois.",
 crumbs=crumbs)

# ------------------------------------------------------------- 404
body404 = '''<section>
  <div class="container" style="max-width:720px;text-align:center">
    <h1>Page not found</h1>
    <p>Sorry, that page does not exist. Try one of these instead:</p>
    <div class="btn-row" style="justify-content:center">
      <a class="btn" href="index.html">Go to Home</a>
      <a class="btn btn-outline" href="free-estimate.html">Get a Free Estimate</a>
    </div>
  </div>
</section>'''
page("404.html", "Page Not Found | Chatham Remodeling Pros", "The page you requested could not be found.", body404,
     "Home remodeling project matching", "Remodeling project matching in Chatham and Springfield, Illinois.")
s = open(os.path.join(OUT, "404.html")).read().replace('<meta name="robots" content="index, follow">', '<meta name="robots" content="noindex">')
open(os.path.join(OUT, "404.html"), "w").write(s)
print("rest ok")
