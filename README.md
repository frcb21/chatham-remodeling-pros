# Chatham Remodeling Pros

Static rank-and-rent lead generation website for Chatham, Springfield, Rochester, Sherman, Auburn, and Sangamon County, IL. Plain HTML, CSS, and JavaScript: no frameworks, no build step, no external fonts or trackers.

Live preview (GitHub Pages): https://frcb21.github.io/chatham-remodeling-pros/

## Pages

| File | Purpose |
|---|---|
| index.html | Home: hero estimate form, winter indoor remodeling, services, 3-step matching, cost snapshot, service area, FAQ |
| kitchen-remodeling.html | Kitchen remodeling |
| bathroom-remodeling.html | Bathroom remodeling |
| basement-finishing.html | Basement finishing |
| decks-and-additions.html | Decks, porches, and home additions |
| cost-guide.html | 2026 to 2027 cost guide with interactive budget estimator |
| service-areas.html | Service areas |
| free-estimate.html | Dedicated estimate request page |
| 404.html | Not-found page (noindex) |
| sitemap.xml, robots.txt | SEO |
| assets/js/config.js | The only file you edit for the form endpoint and phone number |

All internal links are relative, so the site works both at the GitHub Pages project URL (/chatham-remodeling-pros/) and at the root of a custom domain.

The site describes itself as a local project-matching and free estimate service, not a contractor. It has no reviews, ratings, testimonials, street address, or license numbers.

## Setup (about 3 minutes)

### 1. Turn on form notifications (free Formspree)

1. Go to https://formspree.io and create a free account.
2. Create a new form (for example "Chatham Remodeling Pros") and set the email address where leads should arrive.
3. Copy the form endpoint. It looks like https://formspree.io/f/abcdwxyz
4. Open assets/js/config.js and paste it between the quotes:

   `FORM_ENDPOINT: "https://formspree.io/f/abcdwxyz",`

5. Save and commit. Submit a test request on free-estimate.html and confirm the email arrives (check spam the first time).

Until an endpoint is added, the forms still validate but tell the visitor the online form is not connected yet, so no lead is silently lost while pretending to send.

Web3Forms alternative: set `FORM_ENDPOINT: "https://api.web3forms.com/submit"` and add `<input type="hidden" name="access_key" value="YOUR_KEY">` inside each `<form>` (there are forms on index, kitchen, bathroom, basement, decks, and free-estimate).

### 2. Connect the custom domain chathamremodelingpros.com

1. Buy the domain (about $10 to $12 per year) at any registrar.
2. In the registrar's DNS settings, add these records:
   - Four A records for the root (@): 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - One CNAME record for www pointing to frcb21.github.io
3. On GitHub: repository Settings, Pages, Custom domain: enter chathamremodelingpros.com and Save. GitHub creates a CNAME file in the repo.
4. Wait for the DNS check, then tick Enforce HTTPS.
5. Update the absolute URLs (canonical tags, og:url, JSON-LD, sitemap.xml, robots.txt) from https://frcb21.github.io/chatham-remodeling-pros/ to https://chathamremodelingpros.com/. The helper scripts in this folder can rebuild the pages; otherwise use find-and-replace.
6. Add the domain to Google Search Console and submit https://chathamremodelingpros.com/sitemap.xml.

### 3. Add a local 217 tracking number later (optional)

When you have a call tracking number (CallRail, Twilio, etc.), open assets/js/config.js and fill in:

```js
PHONE_TEL: "+12175550100",
PHONE_DISPLAY: "(217) 555-0100"
```

Every phone slot on the site (footer and sidebars) automatically switches from "Request your estimate online" to a tap-to-call link.

## Rebuilding pages

The HTML pages are generated from shared header, footer, and form partials in build_pages_part1.py, build_pages_part2.py, and build_pages_part3.py:

```bash
python3 build_pages_part1.py && python3 build_pages_part2.py && python3 build_pages_part3.py
```

You can also edit the .html files directly; the scripts are only a convenience.

## Cost sources used

- HomeBlue, Kitchen Remodeling Cost in Springfield, Illinois
- HomeBlue, Bathroom Remodeling Cost in Springfield, Illinois
- HomeBlue, Cost to Finish a Basement in Springfield, Illinois
- JDB Home Solutions, How Much Does a Deck Cost in Springfield, IL?
- Home Addition Cost Calculator and BuildCost, Illinois home addition costs (2026)
- Village of Chatham, Building Permits & Zoning: https://chathamil.gov/services/building-permits-and-zoning
