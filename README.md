# Iota Insights

Static academic website for `iotainsights.org`: **21 pages**, including five main pages, four research-category subpages, a privacy page and 11 researcher profiles. The publication library contains 18 unique publications organized into five sections. **Steps 16–18: COMPLETE.** Live website: https://iotainsights.org/

Step 18 SEO and final verification are complete; Google Search Console verification/submission and discovery of all 21 pages were confirmed by the owner. See SEO.md for results and maintenance. Step 19 is not started.

## Local preview and build

Python 3.9+ and Jinja2 build plain HTML, CSS and JavaScript. Prefer a maintained Python version for a new environment. A database is not needed for the static site; the separately hosted visitor counter uses Cloudflare Workers/D1.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Preview: **http://127.0.0.1:8000/**. Edit source files, not `_site/`. Each build replaces `_site/`. The foundation-only preview is available with `--preview`; do not deploy `_preview/`.

For GitHub Pages project-path compatibility:

```sh
.venv/bin/python scripts/build.py --base-path /iota-insights
# Restore the custom-domain/root preview afterward:
.venv/bin/python scripts/build.py
```

Deploy only the generated `_site/` artifact after approval, never the repository root. `.nojekyll` is generated. GitHub Pages and HTTPS are active through the manually gated Actions workflow. These build commands do not publish. The GitHub Pages origin is already allowed by the counter. Custom-domain setup remains outside the completed Step 16.

## Content maintenance

- `src/data/site.json`: branding, navigation, confirmed contact details and social URLs. Missing social URLs are hidden.
- `src/data/home.json`, `about.json`, `banners.json`: page copy and imagery.
- `src/data/categories.json`: Poverty → Hunger and Food Security → Inequality → Climate and Sustainability. Home, Research and About area links open the relevant Publications section.
- `src/data/publications.json`: APA-style entries, categories, DOI and available publication/PDF URLs. Search is limited to this page. Repeated placement across categories is intentional.
- `src/data/people.json`: four Leadership members and seven Research Team members; photographs, biographies and academic links. Shared profile templates generate routes automatically. Add real records; do not create empty cards or invented information.
- `src/data/research.json`: currently empty. Category pages honestly show that no project entries have been supplied; published papers are available in Publications.
- `src/templates/` and `src/assets/css/site.css`: reusable layouts and responsive styles.
- `data/`: frozen, documented source snapshots. `.venv/bin/python scripts/prepare_charts.py` reproduces the charts offline. Historical basic-needs estimates and modern $3/day (2021 PPP) estimates remain separate. Archived inequality/temperature plots are not shipped in the website output.

See [CONTENT_GUIDE.md](CONTENT_GUIDE.md), [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md), and [ASSET_CREDITS.md](ASSET_CREDITS.md). Current owner instructions and this audit supersede older placeholder instructions in historical documentation. Profile photos use compact web JPEGs; `photo_card` optionally supplies a smaller card thumbnail. Original portraits are preserved only in the excluded local archive. On macOS, `scripts/optimize_portraits.py` prepares delivery copies after a supplied photo update; ordinary builds need only Python/Jinja2.

## Current verification commands

```sh
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m pip install -r requirements-dev.txt
# Requires local Google Chrome and a running root preview:
.venv/bin/python -m tests.predeployment_browser
# Requires axe-core 4.10.3 saved outside the repository:
.venv/bin/python -m tests.site_audit /tmp/iota-axe-4.10.3.min.js
```

The site audit covers all 21 routes, five viewport widths, root and project paths, 200% text reflow, image decoding, internal files/fragments, accessibility and sampled local loading performance. It restores the root build. Browser testing uses Chrome; it does not certify every browser or replace manual assistive-technology review. Test fixtures are isolated and never included in `_site/`. Older stage-specific browser scripts document historical UI expectations; the commands above are the current acceptance suite.

The temporary axe checker is available from `https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.3/axe.min.js`; it is not a website dependency. Reports/screenshots are saved to ignored `test-results/`. See [TESTING_REPORT.md](TESTING_REPORT.md) for findings and limitations.

## Visitor counter

The authorized backend and website are live. About alone displays the compact two-year counter beneath the social icons. Counts use at least four digits. Local previews are read-only and do not create production visits. Live production tracking is restricted to `https://monishankar365.github.io`, `https://iotainsights.org` and `https://www.iotainsights.org`.

See [backend/visitor-counter/README.md](backend/visitor-counter/README.md) for setup, session behavior, America/Chicago annual rollover, privacy and backup procedures. Tests cover isolated SQLite/Worker logic, native local persistence, browser behavior and live read-only integration. Never send synthetic visits to the production endpoint. The privacy policy discloses aggregate session tracking.

## Repository and backup boundaries

`.gitignore` excludes virtual environments, generated sites, browser artifacts, dependencies, Cloudflare state, environment secrets, database files, local archives and original design uploads. Public researcher biographies/photos and contact addresses are owner-supplied website content. Backend account/database identifiers and the public endpoint are configuration identifiers, not API credentials; credentials remain outside the repository.

`design-references/`, `.local-archive/` and `.local-backups/` remain local only. Unused image versions and unpublished editorial records were archived, rather than destroyed. Original logo artwork remains local; web copies are tracked. Web image copies have nonvisual EXIF/IPTC metadata removed without changing encoded image pixels. Do not place confidential documents or credentials under `src/assets/`, because that directory is copied into public output.

Local backups and the Git checkpoint are recorded in the December 31 pre-deployment audit. The approved source and website are published; DNS remains unchanged.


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


## Step 18: IN PROGRESS — January 1, 2027

Added generated canonical URLs, sitemap/robots, social-sharing metadata and truthful JSON-LD from existing content. All 30 unit tests pass; public artifact validation passes. Design/body content preserved. Google Search Console verification and sitemap submission await the owner account; see SEO.md. Email configuration and Step 19 are excluded.


## Step 18 verification — January 1, 2027

Website SEO implementation is deployed and verified at https://iotainsights.org/ (run 53123557507, commit fa4a27d). Public sitemap.xml lists all 21 canonical HTTPS routes; robots.txt references it. All 21 canonical/social/JSON-LD metadata checks pass. All 21 visible HTML body sections were compared with the preceding deployment and remained identical. All 30 unit tests, artifact validation, 42 live mobile/desktop route checks and 42 axe scans pass, as do publication search, keyboard navigation, image decoding and read-only counter integration.

External destination checks: 39 URLs, 26 successful HTTP 200 responses, 13 HTTP 403 restrictions (11 ORCID, Scopus and one Wiley chapter). Supplied social URLs returned 200. Restrictions are not evidence of dead links and remain manual-review items; no guessed replacements. Metadata validation parses JSON-LD and checks expected entities/URLs; no claim of Google Rich Results certification or guaranteed rankings/indexing.

Final uncached Chrome mobile lab samples at 375px, 150ms latency and 200KB/s download (no CPU throttling): Home LCP 1.556s/CLS 0; Publications LCP 2.524s/CLS 0.065; Subrata Paul profile LCP 1.780s/CLS 0. These are sampled lab measurements, not field Core Web Vitals. No design/content changes were made to chase scores.

Step 18 remains IN PROGRESS solely for owner-operated Search Console DNS verification and sitemap submission confirmation, plus manual review of access-restricted academic links. Detailed steps: SEO.md. Email configuration is excluded; Step 19 has not started.


## Step 18: COMPLETE — January 1, 2027

Live site: https://iotainsights.org/. Owner confirmed successful Google Search Console domain ownership verification, sitemap submission and discovery of all 21 pages. This account-side result is owner-confirmed; the agent independently verified the public sitemap, robots and metadata. Discovery is not a guarantee that every page is indexed or ranked.

Final verification: 30 unit tests; artifact validation; 42 live page checks across 375px/1440px; 42 axe scans with zero violations; publication search/reset, mobile keyboard navigation, image loading and About-only counter display. All 77 deployed public files exactly match the tested build over HTTPS. Canonicals, social metadata and safely serialized JSON-LD are valid on all 21 pages. Visible HTML bodies were preserved by the SEO change.

Security checks: GitHub ownership remains verified, HTTPS enforced, and HTTP/www redirects preserve page paths. Scanned 150 tracked files for excluded private paths and common credential patterns with no findings; no insecure HTTP references were found in rendered markup. The isolated Worker/SQLite suite passed parallel deduplication, inactivity, two annual rollovers, history retention, bot/origin/input/rate controls. Production test visits were blocked. These checks are scoped verification, not a penetration test or guarantee against every vulnerability.

Final uncached mobile Chrome lab samples (375px, 150ms latency, 200KB/s download, no CPU slowdown): Home LCP 1.556s / CLS 0; Publications LCP 2.572s / CLS 0.065; Subrata Paul profile LCP 1.800s / CLS 0. Results are lab samples rather than field Core Web Vitals; the Publications sample is slightly above the 2.5-second LCP target. No redesign or content alteration was made.

The prior complete external-link check returned 26 HTTP 200 responses, including supplied social links. Thirteen destinations (11 ORCID, Scopus, one Wiley chapter) restrict automated access; they remain unmodified and cannot be certified by this audit. This is a documented third-party verification limitation, with no confirmed missing internal file or broken internal link.

Final source archive, Git bundle and SHA-256 checksums are saved locally under .local-backups/step18-final-2027-01-01*. Backups and test reports remain excluded from public Git. Email configuration is excluded. Step 19 has not started and requires owner approval.
