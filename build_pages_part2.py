#!/usr/bin/env python3
"""Service pages, cost guide, service areas, free estimate, 404."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_pages_part1 import *  # noqa

def service_page(filename, title, desc, crumb, h1, intro, content, faqs, service_name, service_desc, form_heading):
    crumbs = [("index.html", "Home"), (filename, crumb)]
    body = page_hero(crumbs, h1, intro) + f'''
<section>
  <div class="container two-col">
    <article>
{content}
    </article>
    <aside>
      {form(filename.split(".")[0] + "-form", compact=True, heading=form_heading, sub="Free and no obligation. Share a few details and we will follow up.")}
      <div style="margin-top:1.2rem">{phone_slot()}</div>
    </aside>
  </div>
</section>

<section class="section-alt" id="faq">
  <div class="container" style="max-width:860px">
    <div class="section-head"><span class="eyebrow">FAQ</span><h2>{crumb} questions</h2></div>
    {faq_html(faqs)}
  </div>
</section>
{cta_band()}'''
    page(filename, title, desc, body, service_name, service_desc, faqs=faqs, crumbs=crumbs)

RELATED = '''<h2>Related pages</h2>
      <ul>
        <li><a href="cost-guide.html">2026 to 2027 Chatham and Springfield remodeling cost guide</a></li>
        <li><a href="service-areas.html">Service areas across Sangamon County</a></li>
        <li><a href="free-estimate.html">Request a free estimate</a></li>
      </ul>'''

# ------------------------------------------------------------- KITCHEN
KITCHEN_FAQ = [
 ("How much does a kitchen remodel cost in Springfield, IL?",
  "Published Springfield cost guides put kitchen remodels at roughly $11,300 to $43,000, with small or basic remodels around $11,300 to $16,400, mid-level remodels around $22,500 to $32,700, and large or major remodels around $28,600 to $43,000. These are planning estimates, not quotes."),
 ("How long does a kitchen remodel take?",
  "A typical kitchen renovation takes about four to six weeks of construction, and extensive remodels can take up to three months. Cabinet lead times and layout changes can add time before work starts."),
 ("Do I need a permit for a kitchen remodel in Springfield or Chatham?",
  "A kitchen remodel that moves walls, upgrades electrical, or changes plumbing will most likely need a permit in Springfield. The Village of Chatham says permits may be required for remodeling. Confirm with your local building office before work begins."),
 ("Is winter a good time to remodel a kitchen?",
  "Yes. Kitchens are indoor projects, so winter weather usually does not slow construction, and many contractors have more scheduling openings in the winter months."),
]
kitchen = '''<p class="lead">A kitchen remodel can be a simple refresh or a full layout change. This guide covers common kitchen projects in Chatham and Springfield, typical budget tiers, timelines, and what to plan before you request estimates.</p>

      <h2>Popular kitchen remodeling projects</h2>
      <ul class="checklist">
        <li><strong>Cabinet updates:</strong> refacing, repainting, or replacing cabinets, plus new hardware and soft-close upgrades.</li>
        <li><strong>Kitchen islands:</strong> adding prep space, seating, storage, or an extra sink.</li>
        <li><strong>Countertops:</strong> laminate, butcher block, quartz, or granite, depending on budget and style.</li>
        <li><strong>Layout changes:</strong> opening walls, moving the sink or range, or improving the work triangle.</li>
        <li><strong>Flooring and lighting:</strong> durable flooring, under-cabinet lighting, and updated fixtures.</li>
        <li><strong>Backsplash and finishes:</strong> tile backsplashes, paint, and trim for a finished look.</li>
      </ul>

      <h2>Typical kitchen remodel budget tiers in the Springfield area</h2>
      <div class="table-wrap">
        <table>
          <caption>Springfield-area kitchen remodel planning ranges</caption>
          <thead><tr><th scope="col">Budget tier</th><th scope="col">Typical range</th><th scope="col">What it often includes</th></tr></thead>
          <tbody>
            <tr><td>Small or basic</td><td>$11,300 to $16,400</td><td>Cosmetic updates, cabinet refresh, new counters or appliances, same layout</td></tr>
            <tr><td>Medium or mid-level</td><td>$22,500 to $32,700</td><td>New cabinets and counters, updated flooring and lighting, minor layout tweaks</td></tr>
            <tr><td>Large or major</td><td>$28,600 to $43,000</td><td>Layout changes, moved plumbing or electrical, island, premium finishes</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note">Typical local planning estimates based on published Springfield, IL kitchen remodeling cost guides (HomeBlue). Your actual quote depends on size, materials, and scope.</p>

      <h2>Kitchen remodel timeline</h2>
      <p>Most kitchen renovations take about four to six weeks once construction begins, and larger projects can take up to three months. Add time before demolition for design, ordering cabinets and countertops, and any required permits.</p>

      <h2>Why plan a kitchen remodel this winter</h2>
      <div class="callout"><p>Kitchen work happens indoors, so cold weather rarely delays it. Winter is a good time to finalize your design, choose cabinets and counters, and get on a contractor's schedule before spring demand picks up.</p></div>

      <h2>Kitchen planning checklist</h2>
      <ul class="checklist">
        <li>Decide whether you want to keep the current layout.</li>
        <li>Measure the kitchen and take photos from each corner.</li>
        <li>List must-haves versus nice-to-haves, such as an island, pantry, or seating.</li>
        <li>Choose a budget tier and keep a contingency for hidden issues behind walls.</li>
        <li>Plan where you will cook and store food during construction.</li>
        <li>Ask whether the project needs a permit and who will pull it.</li>
      </ul>

      ''' + RELATED
service_page("kitchen-remodeling.html",
 "Kitchen Remodeling in Chatham &amp; Springfield, IL | Free Estimates",
 "Plan a kitchen remodel in Chatham or Springfield, IL. Compare typical local budget tiers, timelines, and checklists, then request a free estimate from a local contractor.",
 "Kitchen Remodeling",
 "Kitchen Remodeling in Chatham &amp; Springfield, IL",
 "Cabinets, islands, countertops, and layout changes. Get matched with a local remodeling contractor for a free kitchen estimate.",
 kitchen, KITCHEN_FAQ, "Kitchen remodeling estimates",
 "Free estimates and project matching for kitchen remodeling in Chatham and Springfield, Illinois.",
 "Free Kitchen Estimate")

# ------------------------------------------------------------- BATHROOM
BATH_FAQ = [
 ("How much does a bathroom remodel cost in Springfield, IL?",
  "Published Springfield cost guides list bathroom remodels at roughly $7,200 to $41,900. A partial update is often about $2,500 to $6,400, a small or basic renovation about $7,200 to $15,300, a mid-level renovation about $14,300 to $30,700, and a large or major renovation about $19,400 to $41,900."),
 ("What does a tub-to-shower conversion involve?",
  "It usually means removing the tub, checking and updating plumbing and the shower base or pan, waterproofing the walls, installing tile or a surround, and adding a glass door or curtain. Moving the drain or changing the layout adds cost."),
 ("Why does bathroom ventilation matter?",
  "Showers create a lot of moisture. A properly sized exhaust fan vented to the outside, good waterproofing, and mold-resistant materials help prevent peeling paint, damaged drywall, and mold."),
 ("Can I remodel a bathroom in winter?",
  "Yes. Bathrooms are indoor projects. If it is your only bathroom, ask the contractor how they will keep a working toilet and plan for a few days without a shower."),
]
bath = '''<p class="lead">Whether you want a quick refresh or a full gut renovation, bathroom remodels are a popular indoor winter project. Here is what Chatham and Springfield homeowners typically plan for, with budget tiers and practical tips.</p>

      <h2>Popular bathroom remodeling projects</h2>
      <ul class="checklist">
        <li><strong>Walk-in showers:</strong> replacing a tub with a walk-in or curbless shower, tile walls, niches, and glass doors.</li>
        <li><strong>Tile work:</strong> shower surrounds, floors, and accent walls.</li>
        <li><strong>Vanities and storage:</strong> new vanities, tops, mirrors, and lighting.</li>
        <li><strong>Master bathrooms:</strong> double vanities, larger showers, soaking tubs, and heated floors.</li>
        <li><strong>Guest and hall baths:</strong> practical updates that improve function and resale appeal.</li>
        <li><strong>Accessibility updates:</strong> grab bars, comfort-height toilets, and low-threshold showers.</li>
      </ul>

      <h2>Typical bathroom remodel budget tiers in the Springfield area</h2>
      <div class="table-wrap">
        <table>
          <caption>Springfield-area bathroom remodel planning ranges</caption>
          <thead><tr><th scope="col">Budget tier</th><th scope="col">Typical range</th><th scope="col">What it often includes</th></tr></thead>
          <tbody>
            <tr><td>Partial update</td><td>$2,500 to $6,400</td><td>New toilet, vanity, some tile, and paint</td></tr>
            <tr><td>Small or basic</td><td>$7,200 to $15,300</td><td>Updated fixtures, vanity, flooring, and surround in the same layout</td></tr>
            <tr><td>Medium or mid-level</td><td>$14,300 to $30,700</td><td>Full renovation with tile shower, new vanity, lighting, and flooring</td></tr>
            <tr><td>Large or major</td><td>$19,400 to $41,900</td><td>Larger bathrooms, layout changes, premium tile, tub and shower</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note">Typical local planning estimates based on published Springfield, IL bathroom remodeling cost guides (HomeBlue). Your actual quote depends on size, materials, and scope.</p>

      <h2>Moisture and ventilation basics</h2>
      <p>Bathrooms deal with more moisture than almost any other room. When comparing estimates, ask how the contractor will handle:</p>
      <ul class="checklist">
        <li>Waterproofing behind shower and tub tile.</li>
        <li>An exhaust fan sized for the room and vented outdoors, not into the attic.</li>
        <li>Mold-resistant drywall or cement board in wet areas.</li>
        <li>Sealing and caulking around tubs, showers, and floors.</li>
        <li>Checking for hidden water damage or rot once old fixtures are removed.</li>
      </ul>

      <h2>Bathroom planning checklist</h2>
      <ul class="checklist">
        <li>Decide if the tub stays or becomes a shower.</li>
        <li>Note any soft floors, leaks, or ventilation problems.</li>
        <li>Pick a style and fixture finish early, since special orders take time.</li>
        <li>Plan for another bathroom or a temporary setup during the work.</li>
        <li>Ask about permits if plumbing or electrical will move.</li>
      </ul>

      ''' + RELATED
service_page("bathroom-remodeling.html",
 "Bathroom Remodeling in Chatham &amp; Springfield, IL | Free Estimates",
 "Bathroom remodeling in Chatham and Springfield, IL: walk-in showers, tile, vanities, typical local budget tiers, ventilation tips, and free estimate matching.",
 "Bathroom Remodeling",
 "Bathroom Remodeling in Chatham &amp; Springfield, IL",
 "Walk-in showers, tile, vanities, and master or guest bath updates. Get matched with a local remodeling contractor for a free bathroom estimate.",
 bath, BATH_FAQ, "Bathroom remodeling estimates",
 "Free estimates and project matching for bathroom remodeling in Chatham and Springfield, Illinois.",
 "Free Bathroom Estimate")

# ------------------------------------------------------------- BASEMENT
BASE_FAQ = [
 ("How much does it cost to finish a basement in Springfield, IL?",
  "Published Springfield cost guides put basement finishing at roughly $37 to $68 per square foot. Examples include about $18,000 to $34,000 for a 500 sq ft basement, $29,000 to $54,000 for 800 sq ft, and $37,000 to $68,000 for 1,000 sq ft. Adding a bathroom or kitchen raises the cost."),
 ("Do I need an egress window in a basement bedroom?",
  "Bedrooms generally need an emergency escape and rescue opening, often an egress window or door, to meet building code. Requirements are enforced locally, so confirm with your building office and contractor before planning a basement bedroom."),
 ("Do I need a permit to finish a basement?",
  "Usually, yes. The Village of Chatham lists basement finishing among projects that require a building permit application, and basement finishing in Springfield is likely to need a permit as well. Confirm with your local building office."),
 ("Why finish a basement in winter?",
  "Basement finishing is indoor work. Planning and building during winter can take advantage of contractor openings before the spring season, so the space is ready to use by summer."),
]
basement = '''<p class="lead">An unfinished basement is extra living space waiting to happen. Finished basements in Chatham and Springfield often become rec rooms, home offices, guest suites, gyms, or entertainment areas. Here is how to plan one.</p>

      <h2>Popular basement finishing ideas</h2>
      <ul class="checklist">
        <li><strong>Family and rec rooms:</strong> open space for TV, games, and gatherings.</li>
        <li><strong>Home offices:</strong> a quiet workspace with good lighting and outlets.</li>
        <li><strong>Guest suites:</strong> a bedroom with code-compliant egress and an optional bathroom.</li>
        <li><strong>Wet bars:</strong> a sink, beverage fridge, and counter for entertaining.</li>
        <li><strong>Flooring:</strong> luxury vinyl plank (LVP) is a popular choice because it handles moisture better than many other floors.</li>
        <li><strong>Egress windows:</strong> natural light and emergency exits for basement bedrooms.</li>
      </ul>

      <h2>Typical basement finishing costs in the Springfield area</h2>
      <div class="table-wrap">
        <table>
          <caption>Springfield-area basement finishing planning ranges</caption>
          <thead><tr><th scope="col">Basement size</th><th scope="col">Typical range</th></tr></thead>
          <tbody>
            <tr><td>Any size, per sq ft</td><td>$37 to $68</td></tr>
            <tr><td>500 sq ft (20 x 25)</td><td>$18,000 to $34,000</td></tr>
            <tr><td>600 sq ft (20 x 30)</td><td>$22,000 to $41,000</td></tr>
            <tr><td>800 sq ft (20 x 40)</td><td>$29,000 to $54,000</td></tr>
            <tr><td>1,000 sq ft (25 x 40)</td><td>$37,000 to $68,000</td></tr>
            <tr><td>Add a basement bathroom</td><td>$8,000 to $26,000</td></tr>
            <tr><td>Add a wet bar</td><td>$4,000 to $6,000</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note">Typical local planning estimates based on published Springfield, IL basement finishing cost guides (HomeBlue). Projects with bathrooms or kitchens land at the higher end.</p>

      <h2>Moisture checks before you finish</h2>
      <div class="callout"><p>Fix water problems before framing and drywall go in. Finishing over a damp basement can lead to mold, damaged flooring, and costly repairs later.</p></div>
      <ul class="checklist">
        <li>Look for water stains, efflorescence (white powder), or musty smells on walls and floors.</li>
        <li>Check that gutters and downspouts carry water away from the foundation.</li>
        <li>Make sure the yard slopes away from the house.</li>
        <li>Ask whether a vapor barrier, insulation type, or dehumidifier is recommended.</li>
        <li>Address cracks or seepage with a waterproofing professional if needed.</li>
      </ul>

      <h2>Why winter is ideal for basement finishing</h2>
      <p>Basement work is indoors, and basements stay usable through cold weather. Starting in winter lets you plan the layout, settle permits, and schedule the build while many contractors have more availability, so the space can be finished before summer.</p>

      <h2>Basement planning checklist</h2>
      <ul class="checklist">
        <li>Decide how the space will be used.</li>
        <li>Measure the basement and note ceiling height, ductwork, and mechanicals.</li>
        <li>Check for moisture issues first.</li>
        <li>Plan egress if you want a bedroom.</li>
        <li>Confirm permit requirements with your village or city.</li>
      </ul>

      ''' + RELATED
service_page("basement-finishing.html",
 "Basement Finishing in Chatham &amp; Springfield, IL | Free Estimates",
 "Basement finishing in Chatham and Springfield, IL: egress windows, LVP flooring, rec rooms, offices, wet bars, moisture checks, local cost ranges, and free estimates.",
 "Basement Finishing",
 "Basement Finishing in Chatham &amp; Springfield, IL",
 "Rec rooms, home offices, guest suites, and wet bars. Get matched with a local remodeling contractor for a free basement finishing estimate.",
 basement, BASE_FAQ, "Basement finishing estimates",
 "Free estimates and project matching for basement finishing in Chatham and Springfield, Illinois.",
 "Free Basement Estimate")

# ------------------------------------------------------------- DECKS
DECK_FAQ = [
 ("How much does a deck cost in Springfield, IL?",
  "One Springfield deck builder lists installed costs of about $15 to $25 per sq ft for pressure-treated pine, $28 to $45 per sq ft for mid-range composite, and $45 to $60 or more per sq ft for premium PVC composite. A 16 x 20 pressure-treated deck is roughly $9,600 to $16,000, and the same size in composite is roughly $17,920 to $28,800."),
 ("Composite or pressure-treated wood: which is better?",
  "Pressure-treated wood costs less up front but needs regular staining or sealing. Composite costs more initially but needs little maintenance beyond occasional cleaning. The right choice depends on budget, how much upkeep you want, and the look you prefer."),
 ("Do I need a permit for a deck in Springfield?",
  "Springfield generally requires a building permit for decks that are 30 inches or more above grade, attached to the house, or larger than 200 square feet. The Village of Chatham handles permits for decks and other structures too, so check with your local office."),
 ("When should I plan a spring deck or addition?",
  "Winter is a good time to design, compare estimates, and apply for permits so construction can start when the weather allows. Springfield deck permitting can take a couple of weeks, so starting early helps avoid spring delays."),
]
decks = '''<p class="lead">Decks, porches, and additions add living space and value. Winter is the time to plan: settle the design, compare estimates, and line up permits so your project is ready when spring building season starts.</p>

      <h2>Deck and porch projects</h2>
      <ul class="checklist">
        <li>New decks and deck replacements.</li>
        <li>Covered porches, screened porches, and pergolas.</li>
        <li>Railing upgrades, stairs, and built-in benches.</li>
        <li>Deck lighting and electrical for outdoor living.</li>
      </ul>

      <h2>Composite vs. pressure-treated wood</h2>
      <div class="table-wrap">
        <table>
          <caption>Springfield-area deck planning ranges, installed</caption>
          <thead><tr><th scope="col">Material</th><th scope="col">Per sq ft installed</th><th scope="col">16 x 20 deck estimate</th><th scope="col">Maintenance</th></tr></thead>
          <tbody>
            <tr><td>Pressure-treated pine</td><td>$15 to $25</td><td>$9,600 to $16,000</td><td>Annual staining or sealing</td></tr>
            <tr><td>Cedar</td><td>$20 to $35</td><td>$12,800 to $22,400</td><td>Every 2 to 3 years</td></tr>
            <tr><td>Composite (mid-range)</td><td>$28 to $45</td><td>$17,920 to $28,800</td><td>Occasional cleaning</td></tr>
            <tr><td>Premium PVC composite</td><td>$45 to $60+</td><td>$28,800 to $38,400+</td><td>Minimal</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note">Typical local planning estimates based on a published Springfield, IL deck cost guide (JDB Home Solutions). Railings, stairs, demolition, and permits may be separate line items.</p>

      <h2>Home additions</h2>
      <p>Room additions, such as a family room, bedroom, sunroom, or primary suite, are bigger projects that involve foundations, framing, roofing, insulation, and often HVAC, electrical, and plumbing.</p>
      <div class="table-wrap">
        <table>
          <caption>Springfield-area addition planning ranges</caption>
          <thead><tr><th scope="col">Addition type</th><th scope="col">Typical range per sq ft</th></tr></thead>
          <tbody>
            <tr><td>Mid-range finished addition, Springfield capital region</td><td>$140 to $270</td></tr>
            <tr><td>Example: 300 sq ft addition, Illinois statewide range</td><td>$45,300 to $105,300</td></tr>
          </tbody>
        </table>
      </div>
      <p class="note">Typical planning estimates based on published Illinois and Springfield-area home addition cost guides (Home Addition Cost Calculator and BuildCost, 2026). Additions vary widely with design, foundation, and finishes.</p>

      <h2>Spring build planning and permits</h2>
      <ul class="checklist">
        <li><strong>Village of Chatham:</strong> permits may be required for additions, decks, and other structures. The Village also notes placement, property line, and utility locating requirements for outdoor structures.</li>
        <li><strong>City of Springfield:</strong> structural alterations, foundations, and decks generally require permits through Building and Zoning in the Office of Public Works.</li>
        <li><strong>Timing:</strong> design and permitting in winter helps avoid delays once spring arrives.</li>
        <li><strong>Footings:</strong> deck footings in this area are typically dug to the frost line, about 42 inches deep.</li>
      </ul>

      <h2>Deck and addition planning checklist</h2>
      <ul class="checklist">
        <li>Decide how you will use the space and how many people it should hold.</li>
        <li>Choose materials based on budget and maintenance preferences.</li>
        <li>Check setbacks and HOA rules if they apply.</li>
        <li>Ask for itemized estimates that list footings, railings, stairs, and permits.</li>
        <li>Schedule estimates in winter for a spring start.</li>
      </ul>

      ''' + RELATED
service_page("decks-and-additions.html",
 "Decks, Porches &amp; Additions in Chatham &amp; Springfield, IL",
 "Deck, porch, and home addition planning in Chatham and Springfield, IL. Compare composite vs. pressure-treated decks, local cost ranges, permits, and get a free estimate.",
 "Decks &amp; Additions",
 "Decks, Porches &amp; Home Additions in Chatham &amp; Springfield, IL",
 "Plan your spring deck, porch, or addition this winter. Get matched with a local contractor for a free estimate.",
 decks, DECK_FAQ, "Deck, porch, and home addition estimates",
 "Free estimates and project matching for decks, porches, and home additions in Chatham and Springfield, Illinois.",
 "Free Deck or Addition Estimate")

print("services ok")
