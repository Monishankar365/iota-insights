# Technical decisions — Step 10

Decision date: December 12, 2026.

## Technology and rationale

Use semantic HTML5, modern CSS, JSON content, and **Python + Jinja2** for local static generation. Pin Jinja2 3.1.6 and its runtime dependency MarkupSafe 3.0.3 in `requirements.txt`. Browser testing is optional tooling, not a production dependency.

This small content-focused academic site needs reusable layouts, editorial control, and predictable output. Jinja provides inheritance, includes, macros, and automatic HTML escaping without a client framework. Python is already available in this workspace; Node/npm are not. Eleventy was considered, but would add a new runtime here. A React application would add client-side complexity without a current application requirement. Plain duplicated HTML would make shared layout maintenance harder.

The tradeoff is owning a small build script rather than adopting a full static-site generator. Keep it limited to data loading, validation, template rendering, and asset copying. Do not grow it into a custom template engine or CMS. Templates use established Jinja syntax; content stays portable JSON.

Sources consulted: [Jinja introduction](https://jinja.palletsprojects.com/en/stable/intro/), [Eleventy documentation](https://www.11ty.dev/docs/), and [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages).

## Architecture

`src/data` → validated content → Jinja layouts/components → `_site` static files.

- `base.html` supplies language, metadata, viewport, stylesheet, skip link, and shared header/footer.
- Header and footer are separate includes. Navigation is generated from one ordered list. Unbuilt destinations are plain text, not broken links.
- `components.html` owns navigation, research category cards, publication records, and researcher cards.
- Layouts cover a general editorial page, research category index, publication list, and researcher profile. Later pages extend these templates rather than copy shared markup.
- `pages.json` explicitly controls routes, templates, titles, and publication status. Empty initially. Profiles resolve `person_id` against the people collection; unpublished or missing people are not emitted.
- All user-editable strings autoescape; no raw HTML is accepted in content fields. Descriptions and About sections use plain text paragraphs.
- All asset and link paths pass through the `url` filter. Internal routes start with `/`; pretty URLs end in `/` and emit `index.html`. External HTTPS links are preserved. Invalid schemes and traversal paths fail the build.
- Validate unique collection IDs, known categories, required published-person fields, and unique safe routes. Expand record validation when Steps 12–13 introduce complete content workflows.
- Do not require a browser-side API or database. Add small progressive JavaScript only where needed later, such as publication filtering; core content must remain available without it.
- No service worker, analytics, cookies, web fonts, CDN, or remote asset requests are introduced by this foundation.

## Free GitHub Pages compatibility

GitHub Pages serves static HTML/CSS/JavaScript and offers free hosting for public repositories under GitHub Free. Future private-repository hosting depends on the account's plan; no account assumptions or changes were made.

The output has no runtime Python requirement. A future deployment can build locally or in CI and publish only `_site/`. `.nojekyll` avoids unintended Jekyll processing. No workflow or remote is created now.

Build with no prefix for `iotainsights.org` or an account-root site. For a project site use `--base-path /iota-insights-website`. Production output stays at the artifact root; only URLs are prefixed. The optional preview nests output under the prefix so a local HTTP server can reproduce project-path hosting.

## Scope boundary

Step 10 establishes usable template contracts and responsive styles, not the complete pages assigned to Steps 11–14. The footer currently has an explicit text wordmark fallback; preparing the actual white logo variant, social icons, and final footer integration belongs to Step 11. Homepage hero assets and charts, final publication filters, profile page population, About content, and policy copy remain pending.

## Step 11 implementation update

The historical Step 10 scope statement above is superseded for homepage work. Home and a local-preview privacy page now build normally. Homepage data, three linked overlays, four research illustrations, generated white logo, and social placeholders are integrated. The original logo is preserved and a resized derivative serves the header.

Charts are generated as standalone SVGs from checked-in World Bank/OWID, WID/OWID, and NASA snapshots. Public pages include data tables, CSV subsets, sources, definitions, and methodological notes. The build is offline; the source-preparation script does not fetch data. Plain JavaScript opens native research disclosures when their anchors are followed; native details and data tables work without JavaScript.

The Research and About menu items temporarily target homepage sections. Publications and People remain non-link labels with coming-soon descriptions. Four research cards point to on-page summaries, with dedicated subpage URLs preserved separately for Step 12. This avoids both broken destinations and premature implementation of future steps.

## Step 12 implementation update

Research and Publications now have live local routes; all four research category routes are implemented and homepage cards use them automatically. About's fallback and People's inactive label remain for their later steps. The text-led Research grid follows the supplied screenshot's hierarchy with original styling.

`scripts/catalog.py` centralizes catalog validation, citation formatting, DOI encoding, published-only collections, and available-year derivation. Category pages render only populated research-status groups and link only to public publication records. Multiple category assignments are supported without duplicating records in the main publication list.

The publication library is static HTML with progressive filtering in `publications.js`; it needs no backend or API. Native labeled search/select controls support area, year, text phrase, and sorting. Filter state is kept in the URL, not cookies or local storage. All content remains accessible with JavaScript disabled. Links use the shared base-path filter; no client-side router is introduced.

Tests use synthetic metadata and a generated test PDF only inside temporary output directories. The actual data files remain empty. Real DOI resolution and real publication-PDF content cannot be checked until genuine records are supplied; tests verify URL construction, optional-link suppression, base paths, and a local PDF download end to end.

No actual research records, publications, or people are fabricated. The local design preview uses only neutral component labels and the approved category names. It has `noindex, nofollow`, is generated only with `--preview`, and is not included in production output.

## Step 13 — static people and profiles

People reads one JSON collection. The build generates routes for published people automatically and removes obsolete output on rebuild. Nine unpublished blank records support initial content entry; capacity is five leaders and ten team members. `scripts/people.py` validates required fields, groups, publication references, HTTPS optional links and local assets/CVs before writing output. Shared cards and one profile layout avoid duplicated page code. No client JavaScript or server runtime is needed. Unknown publication IDs fail validation; draft publications and absent optional links are hidden.

## Step 14 — About/contact architecture

Added a static About layout reading `about.json` and shared category data. All five primary navigation destinations now resolve to implemented pages. Contact and collaboration descriptions and nullable emails are centralized in `site.json`; the common footer exposes a stable `contact` anchor. No backend or third-party form service is needed. Social confirmation messaging is conditional on missing configured URLs.

## Step 15 — integrated verification and delivery

Added a reproducible local integration audit covering every real route at root/project paths, axe accessibility, 200% text reflow, internal links/assets and throttled Chrome loading metrics. The optional pinned axe script is temporary test tooling, never production JavaScript. Image delivery uses responsive hero derivatives and smaller logo JPEGs with original files retained. Core site data remain local JSON and templates; no runtime dependency or hosting service was added. See TESTING_REPORT.md for measurements and limitations.

## Optional aggregate visit counter — December 27, 2026

Keep GitHub Pages static; use a separate optional Cloudflare Worker with private D1 binding. `src/data/visitor_counter.json` controls activation and endpoint. Backend starts disabled. The backend has no public administrative endpoints or frontend secrets. Annual totals are updated by a SQLite insert trigger inside a transactional batch; expiring deduplication rows are separate from permanent yearly records. Server years use America/Chicago and do not trust the browser clock. A continuing session crossing Jan 1 remains attributed to its original year.

The compact About-only display uses four-digit minimum counts (December 29 owner revision); larger totals expand honestly. Unknown pre-activation traffic is not backfilled. Approximate session metrics are not unique-human metrics. See backend/visitor-counter/README.md for privacy, limits, setup and local/deployed testing distinction.

## Counter activation — December 29, 2026

The backend is now active on workers.dev with private D1. The local website uses a read-only origin allowlist so preview/testing cannot inflate recorded production sessions. Production origins are iotainsights.org and www.iotainsights.org (HTTPS). Activation timestamp is recorded separately from totals; zero prior recorded sessions is not an estimate of earlier traffic. `entry.js` isolates the default Worker export from test helpers. Bot score 0 is uncomputed, not automatically blocked. See backend/visitor-counter/README.md for current operation; earlier disabled/pending notes are historical.
