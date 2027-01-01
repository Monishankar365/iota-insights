# IOTA Insights — Project Instructions

## Scope and current stage
- Build an independent academic and research website branded **iota insights**, intended for **iotainsights.org**.
- Steps 8.1 and 8.2 are documentation only. Do not begin website coding, generate images, install dependencies, make commits, connect to GitHub, or publish until further instructions authorize that work.
- Steps 10–14 are authorized and complete: foundation, homepage, Research/category pages, Publications, People/profile system, About, and footer contact integration are implemented. Use Python/Jinja2, JSON content, and plain HTML/CSS as documented in TECHNICAL_DECISIONS.md. Step 15 integration testing is complete. Step 16 was explicitly approved and completed; GitHub Pages is live. Step 17 was approved and completed: https://iotainsights.org/ uses enforced HTTPS and www redirects. Step 18 is approved and complete: SEO, Search Console confirmation, final verification and backup. Step 19 requires separate approval. Email configuration remains excluded.
- Read DESIGN_SYSTEM.md and CONTENT_GUIDE.md before extending the foundation. Build with `.venv/bin/python scripts/build.py`; use `--preview` only for the local component preview. Run the applicable checks documented in README.md.
- Preserve existing assets. The supplied logo is `IOTA Insights Torch Logo.png` in the project root.
- Consult `PROJECT_PLAN.md` for requirements and acceptance criteria and `DESIGN_REFERENCES.md` for design and sourcing guidance.

## Required homepage
1. **Header:** Use the supplied logo. Navigation order: Home | Research | Publications | People | About.
2. **Hero:** Create and use one large, full-width image, with three editable text boxes over it. Each box must support adding an optional hyperlink later.
3. **What We Do:** Introduce iota insights, its research objectives, and academic mission. Per the December 13 homepage revision, show only the global poverty graph in Evidence in Perspective, using a large responsive shaded area chart and evidence-based editorial message. Retain the source datasets for inequality and temperature as archived material, but do not display those graphs on the homepage. Use verified, reliable data and proper citations; never fabricate values.
4. **Selected Areas of Research:** Present Poverty; Hunger and Food Security; Climate and Sustainability; and Inequality, each with a relevant image, title, and clickable link.
5. **Footer:** Use a dark, multi-column layout with a white version of the supplied logo, institutional description, contact information, research collaboration email, social media icons, location, copyright, and privacy policy.
6. Exclude **Updates** and **In the News** sections.

## Research, Publications, and People requirements
- **Research:** Follow the supplied research category screenshot's general layout. Show four clickable categories: Poverty; Hunger and Food Security; Climate and Sustainability; Inequality. Each needs a title, brief description, and dedicated subpage supporting completed research, ongoing research, working papers, and in-press papers.
- **Publications:** Organize all academic publications by those four areas. Support title, authors, publication year, journal name, abstract, DOI, external link, and downloadable PDF where available. Make records easy to add, edit, categorize, and filter.
- **People:** Use a dark Leadership section accommodating up to five people and a white Research Team section accommodating up to ten. Each researcher card displays a photograph, name, designation, and research interests. Both name and photograph link to the individual's profile.
- **Profiles:** Prepare at least nine reusable individual researcher profile pages during implementation. Support full name, photograph, professional designation, affiliation, an About section in the researcher's own words, research interests, Google Scholar, ORCID, LinkedIn, personal website, downloadable CV, selected publications, and other relevant information.
- Do not display empty researcher cards, unused profiles, or unavailable links. Keep unused profile drafts unpublished and automatically reflow the layout as real researchers are added. Capacity requirements are not instructions to fabricate people.
- Do not fabricate researcher information, first-person biographies, affiliations, publications, or links. Use supplied or verified information and appropriately licensed resources.
- Maintain consistent header, navigation, footer, and branding across all pages and subpages. Ensure mobile responsiveness, GitHub Pages compatibility, and easily editable, expandable information using original code.

## Content and implementation rules for later development
- Treat https://opportunityinsights.org/ as design inspiration, not a template to copy. Produce original, professional academic design and writing.
- Make the website responsive on mobile, tablet, and desktop and compatible with GitHub Pages static hosting.
- Keep copy, image references, graph data, citations, navigation, and links easy to edit and maintain using the Step 10 architecture. Avoid duplicating shared templates.
- Use original or appropriately licensed code, images, fonts, and icons; document sources and attribution requirements.
- Use accessible navigation, meaningful image alternatives, readable contrast, keyboard-operable links, and accessible graph descriptions.
- Provisional location: **123, Agricultural Science Building, Texas Tech University, Lubbock, Texas, USA**. Mark it as subject to confirmation; do not infer university affiliation or endorsement.
- Keep unconfirmed contact information, collaboration email, and social URLs as clearly identified, editable placeholders. Do not invent working addresses or accounts.
- Preserve the original logo; create its white footer variant during the later implementation stage.
- Verify graph definitions, coverage, units, and source versions before plotting. Include source links and relevant methodological notes alongside graphs.
- Homepage charts use frozen snapshots under `data/sources/`. Reproduce them with `.venv/bin/python scripts/prepare_charts.py`; do not hand-edit chart values or silently refresh sources. See data/README.md. Run `tests/test_homepage.py` and the applicable browser checks after homepage changes.
- Keep research and publication records in their JSON collections. Only `published: true` records are displayed; validate them with scripts/catalog.py via the normal build. Synthetic test data belongs only in tests and temporary test output, never real content. See CONTENT_GUIDE.md for status groups, citations, PDF rules, and filters.

- People profiles are generated automatically from published JSON records; do not add duplicate profile manifest routes. Keep the nine blank drafts unpublished until genuine information is supplied. Follow CONTENT_GUIDE.md and run tests/test_people.py plus tests.people_browser after relevant changes. Synthetic researcher fixtures must stay in tests/temporary output.

- About copy in `about.json` is proposed editorial wording for owner review, not evidence of institutional history or affiliations. Keep contact emails and social URLs null until confirmed. Shared contact descriptions and provisional location status live in `site.json`. Run tests/test_about.py and tests.about_browser after relevant changes.

- Step 15 adds tests.site_audit for full-site link, image, reflow, axe accessibility and performance checks. See TESTING_REPORT.md and README.md for the pinned temporary axe script and coverage limits. Preserve frozen source data, verified contrast colors and original image assets when editing.

- Latest poverty scope: user approved separate historical (basic-needs reconstruction, 1820–2018) and modern ($3/day, 2021 PPP, 1990–2024) plots with a clear definition break. No joined line or PPP equivalence. Use sky-blue styling, approximately decennial labels, and no 2025–2026 nowcasts. See data/README.md for provenance; retain citations in expandable notes rather than prominent editorial text.

- Current research-area order everywhere: Poverty → Hunger and Food Security → Inequality → Climate and Sustainability. Use categories.json as the canonical order for cards, navigation, filters and publication tags.

- Latest owner-supplied content supersedes earlier footer placeholders: info@iotainsights.org; collaboration@iotainsights.org and research@iotainsights.org; and the address in site.json including Department of Agricultural and Applied Economics, Texas Tech University, 2500 Broadway St, Lubbock, TX 79409, USA. Homepage Research Areas has four original image cards on navy, white title panels, then the exact owner-supplied institutional description on white. No directors or researcher names in that description. Preserve the supplied wording.


## December 31 pre-deployment audit superseding notes
The current People collection contains 11 genuine profiles; blank drafts and incomplete editorial records were moved to an excluded local archive. Add new real records using the reusable template; do not restore empty cards. Footer social icons are rendered only when a URL is confirmed. Use the current acceptance commands in README.md; historical browser scripts may encode earlier UI requirements. Keep local archives, original uploads, credentials and tool/database state excluded from Git. Only `_site/` may be used as a future deployment artifact. Step 16 is approved and complete.


## Step 16 authorization — December 31, 2026
Owner authorized GitHub repository setup for `Monishankar365/iota-insights`, GitHub Actions and free GitHub Pages. The owner explicitly approved public upload/publication, which has completed. Custom-domain connection and Step 17 remain unauthorized. Mark Step 16 COMPLETE only after deployment and live verification succeed.


## Step 16: COMPLETE — December 31, 2026

Published with explicit owner approval at https://monishankar365.github.io/iota-insights/.
Repository: https://github.com/Monishankar365/iota-insights.
Successful deployment: https://github.com/Monishankar365/iota-insights/actions/runs/53080988165
(deployed website commit `86f9c40c565c4969aa23d3022e5a7d4cc84e0744`).

Verified 21 live routes at mobile and desktop widths (42 checks), image decoding, navigation, publication search, no horizontal overflow or JavaScript errors, and 42 axe scans with zero reported violations. All 27 unit tests and the project-path artifact validation passed. Live counter GET/CORS and POST preflight passed; About-only display was verified using live totals with the browser visit request intercepted, so testing added no production visits. Session writes, deduplication and annual rollover were tested separately with isolated data.

GitHub Pages uses HTTPS and the manually gated Actions workflow; only `_site/` is deployed. The reviewed source excludes credentials, confidential local archives, backups and tool/database state. The Cloudflare origin update is active without resetting historical records. No custom domain or DNS changes were made; Step 17 has not started.

Remaining independent items: configure/verify contact email delivery (no MX found during the audit), manually confirm external ORCID/Scopus/publisher links that block automated access, and supply missing research-project content when available. These do not block the verified GitHub Pages launch. Browser coverage is Chrome; automated accessibility results do not replace manual assistive-technology review.


## Step 17: COMPLETE — January 1, 2027

Canonical live website: https://iotainsights.org/.

Domain ownership is verified by GitHub and the retained DNS TXT challenge. Apex A records and www CNAME propagated to public resolvers. GitHub's documented remove/re-add procedure restarted stalled certificate provisioning; the resulting certificate is approved for both iotainsights.org and www.iotainsights.org (reported expiry April 1, 2027). Normal TLS validation passed on both names before HTTPS enforcement was enabled. GitHub now reports https_enforced=true.

Verification passed: 12 HTTP/HTTPS apex/www destination and path-preserving redirect checks; all 75 deployed files match the validated build over HTTPS; 21 routes at 375px and 1440px (42 checks); 42 axe scans with zero violations; images, publication search/reset and mobile keyboard navigation; no JavaScript errors or page overflow; 27 unit tests and artifact validation. Counter CORS/preflight and About-only display passed using live read-only totals, with production visit writes intercepted. The displayed year pair is 2026/2027; no historical counts were fabricated. Chrome coverage and automated accessibility limits still apply.

The successful root-domain deployment is run 53083217295, website commit 8d71098. No site-content changes were required for certificate recovery. DNS edits were performed by the owner; this agent changed no DNS/email records. Keep the ownership TXT record and GitHub Pages DNS records. GitHub manages certificate renewal. Email delivery and external academic links that block automated access remain separate follow-up items from the earlier audit.

Documentation and local Git backup updated. Step 18 has not started and requires owner approval.


## Step 18: COMPLETE — January 1, 2027

Live site: https://iotainsights.org/. Owner confirmed successful Google Search Console domain ownership verification, sitemap submission and discovery of all 21 pages. This account-side result is owner-confirmed; the agent independently verified the public sitemap, robots and metadata. Discovery is not a guarantee that every page is indexed or ranked.

Final verification: 30 unit tests; artifact validation; 42 live page checks across 375px/1440px; 42 axe scans with zero violations; publication search/reset, mobile keyboard navigation, image loading and About-only counter display. All 77 deployed public files exactly match the tested build over HTTPS. Canonicals, social metadata and safely serialized JSON-LD are valid on all 21 pages. Visible HTML bodies were preserved by the SEO change.

Security checks: GitHub ownership remains verified, HTTPS enforced, and HTTP/www redirects preserve page paths. Scanned 150 tracked files for excluded private paths and common credential patterns with no findings; no insecure HTTP references were found in rendered markup. The isolated Worker/SQLite suite passed parallel deduplication, inactivity, two annual rollovers, history retention, bot/origin/input/rate controls. Production test visits were blocked. These checks are scoped verification, not a penetration test or guarantee against every vulnerability.

Final uncached mobile Chrome lab samples (375px, 150ms latency, 200KB/s download, no CPU slowdown): Home LCP 1.556s / CLS 0; Publications LCP 2.572s / CLS 0.065; Subrata Paul profile LCP 1.800s / CLS 0. Results are lab samples rather than field Core Web Vitals; the Publications sample is slightly above the 2.5-second LCP target. No redesign or content alteration was made.

The prior complete external-link check returned 26 HTTP 200 responses, including supplied social links. Thirteen destinations (11 ORCID, Scopus, one Wiley chapter) restrict automated access; they remain unmodified and cannot be certified by this audit. This is a documented third-party verification limitation, with no confirmed missing internal file or broken internal link.

Final source archive, Git bundle and SHA-256 checksums are saved locally under .local-backups/step18-final-2027-01-01*. Backups and test reports remain excluded from public Git. Email configuration is excluded. Step 19 has not started and requires owner approval.
