# IOTA Insights — Website Project Plan

## Current status

**Step 18: COMPLETE** — SEO, owner-confirmed Search Console verification/submission, live functionality/security checks and final backup completed January 1, 2027. Step 19 is not started.

**Step 17: COMPLETE** — https://iotainsights.org/ is verified with enforced HTTPS and www redirection. Step 18 is not started.
Latest authorized homepage revision (December 13): Evidence in Perspective displays global poverty using separate historical (1820–2018, cost of basic needs) and modern (1990–2024, $3/day at 2021 PPP) sky-blue area charts, with a clear definition break. This supersedes the historical three-chart requirement below; all other homepage sections are preserved.

Steps 8.1 and 8.2 requirements are documented. Steps 10–14 are implemented and locally verified: the foundation, homepage, common layout, Research/category pages, Publications, People/profile system, About, footer contact integration, and local-preview privacy page are complete. Research/publication content remains unpopulated until genuine records are supplied.

**Step 09: COMPLETE** — requirements and design-material review completed December 12, 2026. Sufficient to begin development when instructed; not a declaration of content completion or launch readiness.

**Step 10: COMPLETE** — static technology, architecture, visual system, reusable templates, local preview, and foundation verification completed December 12, 2026.

**Step 11: COMPLETE** — homepage implementation and local verification completed December 12, 2026. Local review: http://127.0.0.1:8000/ while the preview server is running.

**Step 12: COMPLETE** — Research, four category subpages, and Publications implemented and verified. Real research/publication entries and PDFs remain pending; none are fabricated.

**Step 13: COMPLETE** — People and the reusable profile system are implemented and verified. Nine blank unpublished profiles await real researcher content.

**Step 14: COMPLETE** — About and shared footer contact integration are implemented and locally verified. Institutional wording awaits owner review; actual contact/social details and address confirmation remain outstanding.

**Step 15: COMPLETE** — integrated testing and corrections verified December 13, 2026. See TESTING_REPORT.md for evidence, missing content and testing limits.

**Step 16: COMPLETE** — approved public upload, GitHub Pages deployment and live verification succeeded; custom domain and Step 17 remain unchanged.

- Project: `iota-insights-website`.
- Intended domain: `iotainsights.org`.
- Purpose: an independent academic and research website.
- Supplied asset: `IOTA Insights Torch Logo.png`.
- Local Git was initialized on `main`; no commit or remote setup is part of this step.

## Homepage requirements and acceptance criteria

| Section | Required result |
| --- | --- |
| Header and navigation | Supplied iota insights logo; Home, Research, Publications, People, About in that order; usable mobile navigation. |
| Hero | One newly created, large, full-width image rather than three separate images; three readable, editable overlay text boxes, each with an optional future hyperlink. |
| What We Do | Original introduction describing iota insights, its research objectives, and academic mission; three historical graphs for global poverty, global inequality, and global temperature rise. |
| Research areas | Four image-led entries titled Poverty; Hunger and Food Security; Climate and Sustainability; Inequality. Each has a relevant image and clickable destination. |
| Footer | Dark, multi-column layout; white logo variant; institutional description; contact information; research collaboration email; social icons; location; copyright; privacy policy. |
| Exclusions | No Updates section and no In the News section. |

## Research data requirements
- Obtain and verify actual data from reliable sources before creating graphs. No fabricated or illustrative historical values.
- Record dataset title, publisher, source URL, release/version where available, retrieval date, coverage, units, license, and any transformations.
- Select and document the poverty measure and threshold, inequality measure and population coverage, and temperature anomaly baseline before plotting.
- Distinguish global inequality from within-country inequality; do not substitute an unsupported aggregation.
- Clearly label historical estimates, missing periods, uncertainty, and methodological breaks where applicable.
- Provide visible citations and enough information to reproduce each graph, plus an accessible text summary or data alternative.
- Step 11 selects and verifies frozen World Bank/OWID, WID/OWID, and NASA snapshots; see the completion record below and data/README.md. No dataset is represented as user-approved research.

## Editable content and unresolved details
- Hero text and its three optional URLs: implemented as editable drafts in home.json, linking to homepage sections.
- Mission and institutional description: drafted for review without inventing credentials, affiliations, or accomplishments.
- Research, Publications, People, and profile structures are specified below; final URLs and factual content remain pending. Do not invent publications or people.
- Footer location: **123, Agricultural Science Building, Texas Tech University, Lubbock, Texas, USA** — subject to confirmation.
- Contact details, research collaboration email, social platforms and URLs: clearly marked editable placeholders until confirmed.
- Privacy policy: footer link and local-preview policy implemented; review hosting-specific policy/contact details before launch.
- Hero and research imagery: original AI-assisted illustrations created in Step 11; prompts, paths, and provenance recorded in IMAGE_PROMPTS.md.
- Footer logo: white-on-navy variant created from the supplied logo in Step 11; original preserved.

## Future implementation sequence — awaiting instruction
1. Establish visual direction and organize editable content and asset references using the supplied logo, visually inspected in Step 09.
2. Verify datasets, measures, licensing, and citations for all three historical graphs.
3. Create or source the hero and four research images and prepare the white logo variant.
4. Implement the homepage, Research page and four category subpages, Publications page, People page, and reusable researcher profiles with a maintainable static architecture compatible with GitHub Pages.
5. Verify mobile/tablet/desktop layouts, keyboard navigation, contrast, image alternatives, chart accuracy, citations, and links.
6. Report the implementation for review. GitHub connection, commits, domain configuration, and deployment require subsequent instructions.

## General completion criteria for later development
- Original, professional academic presentation inspired by the reference.
- All required sections appear in the specified order, with excluded sections absent.
- One hero image and three editable overlay text boxes remain usable at small screen sizes.
- All four research areas have appropriate imagery and functioning configured links.
- Footer placeholders and the provisional address are explicit and easy to update.
- Content, graph data, and assets have a documented editing process.
- Static paths and assets work with GitHub Pages hosting; no runtime server dependency is required.
- Code and media are original or appropriately licensed, with attribution where required.

## Step 8.2 — Research page and category subpages
- Follow the general category layout in the user-provided research screenshot.
- Display exactly four research categories, each with a clickable title and brief description: Poverty; Hunger and Food Security; Climate and Sustainability; Inequality.
- Link each category to its own dedicated subpage, also reachable from the corresponding homepage research entry.
- Each subpage supports completed research, ongoing research, working papers, and in-press papers, using actual supplied or verified content.
- Keep category descriptions, research entries, status labels, and destinations easy to edit and expand.

## Step 8.2 — Publications page
- Organize all academic publications using the same four research areas.
- Each record supports publication title, authors, publication year, journal name, abstract, DOI, external link, and downloadable PDF, where available.
- Make publications easy to add, edit, categorize, and filter by research area. Filtering must work with static GitHub Pages hosting.
- Omit unavailable fields or links without inventing metadata or downloads. Only offer PDFs that are available and permitted to be distributed.
- Plan reusable publication records so category subpages and selected publications on profiles can reference consistent information; the storage format remains undecided.

## Step 8.2 — People page
| Section | Background | Capacity |
| --- | --- | --- |
| Leadership | Dark | Up to five people |
| Research Team | White | Up to ten people |

- Follow the supplied screenshots' general portrait-grid layout.
- Each populated card displays photograph, name, designation, and research interests.
- Both name and photograph link to the corresponding individual profile.
- Automatically adjust card positions and columns as researchers are added; support mobile, tablet, and desktop without empty card slots.

## Step 8.2 — Reusable individual profiles
- Prepare at least nine reusable individual researcher profile pages during the later implementation stage, using a shared maintainable structure.
- Each profile supports full name and photograph; professional designation and affiliation; About text in the researcher's own words; research interests; Google Scholar, ORCID, LinkedIn, and personal website links; downloadable CV; selected publications; and other relevant information.
- Keep unused profiles as unpublished drafts excluded from public output, navigation, and listings. Publish only profiles backed by real content; nine is a preparation requirement, not a minimum visible headcount.
- Hide unavailable links and downloads. Do not display empty researcher cards or unused profiles.
- Obtain actual researcher details, authorized photographs, first-person About text, profile URLs, CV files, and publication selections before populating profiles. Do not fabricate any of these.

## Step 8.2 — Cross-page acceptance and pending content
- Maintain the same navigation order, header, footer, logo treatment, and branding throughout all pages.
- Use original code and appropriately licensed resources; ensure mobile responsiveness and GitHub Pages compatibility.
- Document how to add a publication, assign research categories, add a researcher, and publish a completed profile without duplicating page layouts.
- Later verification must cover category destinations, publication filtering, available DOI/external/PDF links, clickable names and photographs, profile links and CV downloads, responsive layouts, and suppression of unused content.
- Real research entries, publication metadata, researcher information, photographs, CVs, and external profile links remain to be supplied or verified. None are invented in these requirements.
- This step updates documentation only; it does not create website pages, profile drafts, code, dependencies, commits, or deployment configuration.

Step 10 selects Python/Jinja2, pinned isolated build dependencies, and the visual palette documented in DESIGN_SYSTEM.md. No deployment workflow is configured.

## Step 09 — Verification report

Reviewed the original Step 8.1 and Step 8.2 instructions, all three supplied screenshots, the logo, `AGENTS.md`, `PROJECT_PLAN.md`, and `DESIGN_REFERENCES.md`.

| Review item | Result |
| --- | --- |
| Reference website | https://opportunityinsights.org/ is accessible; its page content was rechecked. Use as inspiration, with the user's explicit requirements taking priority. |
| Screenshots | All three are accessible in the conversation: research category grid, dark Leadership section, and white Research Team section. Their layout guidance is documented in DESIGN_REFERENCES.md. They are not currently separate files in the workspace. |
| Supplied logo | `IOTA Insights Torch Logo.png` opens successfully. Visually verified navy torch and lowercase wordmark, gray divider, and light background. Suitable as a source asset; web optimization and a white footer variant remain implementation work. This supersedes the earlier deferred-inspection note in DESIGN_REFERENCES.md. |
| Navigation and structure | Home, Research, Publications, People, About; four dedicated research category subpages; individual researcher profiles; footer privacy-policy entry. Shared branding, header, navigation, and footer are required. |
| Homepage | Single full-width hero image and three editable overlay boxes, mission, three cited historical graphs, four linked image-led research areas, dark multi-column footer, and explicit section exclusions are documented. |
| Research and Publications | All four category names, research statuses, publication metadata, available downloads, and editing/filtering requirements are documented. |
| People and profiles | Dark Leadership for up to five, white Research Team for up to ten, clickable names/photos, all card/profile fields, at least nine reusable profiles, automatic reflow, and suppression of unused profiles and unavailable links are documented. |
| Cross-page requirements | Responsive layouts, static GitHub Pages compatibility, original code, licensed resources, maintainability, and no fabricated facts are documented. |

### Clarifications and remaining content
- No missing reference material or conflicting instruction prevents starting development. Screenshots supply layout guidance; their people, branding, and category labels are not IOTA content.
- The single-image hero and three global graphs are explicit IOTA requirements even where the live reference differs. Independently verify graph data; do not reuse the reference's mobility graph as global poverty, inequality, or temperature data.
- Preparing nine reusable profiles is compatible with hiding unused profiles: only populated, real profiles become public. Leadership and team capacities do not require filling all positions.
- Footer contact/social placeholders remain editable as requested; unavailable researcher profile links remain hidden. These are different requirements for different contexts.
- The Step 14 brief now defines About: introduction, mission, vision, objectives, research philosophy, interdisciplinary approach and four research areas. It is implemented with proposed editorial copy; owner review remains pending. No organizational history or affiliations are invented.
- Actual researcher records, authorized portraits, first-person biographies, CVs, research entries, publication metadata, and distributable PDFs are still needed to populate those sections accurately.
- Graph datasets and measures still require selection and verification. Hero/research images, the white logo variant, final text, privacy policy, confirmed contact/social details, and address confirmation remain implementation or content tasks.
- Final palette, typography, implementation framework, content format, and URL conventions are routine future design/technical choices, not missing user requirements.

Step 09 changes are documentation only. No website coding, asset modification, dependency installation, commit, remote connection, or publishing was performed. Await the next instruction before implementation.

## Steps 10–14 — Historical pre-development audit, December 12, 2026

This audit predates the authorized Steps 10–12 implementation. Current status and completion records supersede its findings through Step 14.

Compared the user's instructions, reference website review, three supplied screenshots, logo review, and existing project documentation against the actual workspace files. Inventory including hidden and ignored files, excluding Git internals: `AGENTS.md`, `PROJECT_PLAN.md`, `DESIGN_REFERENCES.md`, `CHANGELOG.md`, `IOTA Insights Torch Logo.png`, and `.DS_Store`. No website pages, stylesheets, scripts, templates, content datasets, package manifest, build configuration, or generated site were found.

| Step | Status | Remaining work |
| --- | --- | --- |
| 10 — Technology, architecture, visual identity | PENDING | Select and document the development technology, static architecture, reusable layouts, editable content/data formats, URL conventions, and build approach. Finalize palette, typography, spacing, responsive behavior, and logo treatments. The supplied logo and design references are inputs, not a finalized visual system. |
| 11 — Home and common navigation/header/footer | PENDING | Implement Home; shared navigation in the required order; supplied header logo; single hero image with three editable boxes and optional links; mission; three verified, cited historical graphs; four linked research images; and the complete dark multi-column footer with white logo. Preserve the exclusions of Updates and In the News. |
| 12 — Research and Publications | PENDING | Implement the four described research categories and dedicated subpages supporting completed/ongoing research, working papers, and in-press papers. Implement editable, categorized, filterable publications with all specified metadata and available DOI/external/PDF links. Populate only supplied or verified records. |
| 13 — People and researcher profiles | PENDING | Implement dark Leadership capacity for five and white Research Team capacity for ten, responsive cards with all required fields and clickable photos/names, and at least nine reusable profile pages with all specified fields and downloads. Hide unused profiles, empty cards, and unavailable links; obtain real researcher content. |
| 14 — About and common footer contact integration | PENDING | Develop the About page with factual mission/institutional content and shared branding. Detailed About copy/layout remain unspecified. Integrate contact information, collaboration email, social links, and the provisional address into the shared footer using the permitted editable placeholders until confirmed. Do not imply university affiliation. |

### Verification limits and completion criteria
- Requirements are documented, but none of Steps 10–14 is fully implemented or verified. The current request establishes the numbered step mapping; no earlier completed development for those steps is present.
- Responsive behavior, navigation, filters, profile visibility, downloads, accessibility, cross-page consistency, and GitHub Pages compatibility cannot be functionally tested without an implementation. They remain unverified, not passed.
- Before marking any development step COMPLETE, inspect its code/content and verify its applicable behavior, responsive layouts, links, and static output. Compatibility must include working asset/page paths on the intended GitHub Pages hosting path.
- Step 09 remains COMPLETE as a requirements review only. It does not certify implementation or launch readiness.
- This audit changes PROJECT_PLAN.md and CHANGELOG.md only. No coding, installation, commit, or deployment was performed. Do not proceed to Step 15 without explicit user approval.

## Step 10: COMPLETE — Foundation implementation

Completed December 12, 2026 within the user's authorized Step 10 scope.

### Implemented
- Python/Jinja2 local static generation with pinned dependencies in an isolated `.venv`; semantic HTML and CSS output, editable JSON, and no production server or Node dependency.
- Shared base, navigation/header/footer includes, research category and publication components, researcher cards, and reusable editorial, research, publication, and profile layouts.
- Original navy/teal/neutral palette, system sans-serif and Georgia typography, 4px-based spacing scale, responsive grids, and dark/white people section conventions. Exact decisions are recorded in DESIGN_SYSTEM.md.
- Configurable root/project-path URLs, safe routes, HTML escaping, draft suppression, and no broken navigation links to unbuilt pages. `.nojekyll` is emitted for future static hosting.
- Local-only component preview separated from production builds. The supplied logo is preserved; assets are copied during build. No fabricated publications or researcher records were introduced.
- README.md, TECHNICAL_DECISIONS.md, DESIGN_SYSTEM.md, CONTENT_GUIDE.md, and ASSET_CREDITS.md explain setup, architecture, editing, hosting, visual identity, and resource provenance.

### Verification
- Eight automated foundation tests passed: template compilation/rendering, project-prefix handling, invalid-link rejection, escaping, optional-link suppression, draft card suppression, profile rendering, record/route validation, and normal-text contrast pairings.
- Local Chrome preview checks passed at 320, 375, 768, 1024, and 1440px for both root and `/iota-insights-website` paths (ten combinations). Checked horizontal overflow, logo/CSS loading, desktop/mobile navigation visibility, keyboard-operated mobile disclosure, and skip-link focus.
- Desktop and mobile preview screenshots were visually inspected. Browser artifacts are local and ignored by Git under `test-results/`.
- Production and preview builds run locally. Production currently emits zero public HTML pages by design; the preview is not the homepage and is not in the production artifact.
- Compatibility is verified at the static-output and local path-handling level; no online deployment or GitHub account integration has been attempted.

### Scope pending at the end of Step 10 (historical)
Step 11 must add the actual homepage, final shared layout integration, hero and research imagery, cited charts, white footer logo, and social icons. Steps 12–14 must complete their page content, interactions, real publication/researcher records, profile instances, About, and policy/contact integration. Foundation templates and preview tests do not claim completion of those pages.

No commit, GitHub connection, domain configuration, or publishing occurred. Await user approval before Step 11.

## Step 11: COMPLETE — Homepage and common layout

Completed December 12, 2026. Public homepage and local-preview privacy page generated locally; no online publication.

### Implemented requirements
- Header uses an optimized derivative of the supplied logo and the exact navigation order Home, Research, Publications, People, About. Mobile navigation works by keyboard and without JavaScript.
- One original full-width landscape hero, with exactly three editable HTML overlay boxes; each supports an optional hyperlink. All three current links reach homepage sections.
- What We Do introduces the initiative and its four research interests without invented achievements or affiliations.
- Three independently sourced historical graphs with visible measures/time ranges, source links, explanatory notes, accessible data tables, CSV downloads, and reproducible SVGs:
  - Global poverty: World Bank PIP via OWID, $3/day at 2021 PPP, World estimates for 1990–2022 (33 points).
  - Global inequality: WID via OWID, global pre-tax income Gini for 1820–2024 (56 source observations). Nonconsecutive-year connectors are dashed; no missing-year values inserted.
  - Temperature: NASA GISTEMP v4, annual global land–ocean anomalies relative to 1951–1980 for 1880–2025 (146 complete years). Incomplete 2026 excluded.
- Four relevant illustrated research cards with clickable links to editable on-page category descriptions. Dedicated subpage destinations remain reserved for Step 12.
- Shared dark multi-column footer includes a white logo variant, description, social icons, editable contact/collaboration placeholders, provisional location, copyright, and working privacy-policy link.
- Updates and In the News are absent. Content, sources, image prompts, asset credits, and maintenance instructions are documented.

### Verification performed
- **12 automated tests passed**, including comparison of every one of the 235 plotted values and CSV rows with frozen raw sources, regenerated SVG equivalence, source checksums, correct definitions/time windows, optional hero links, and required section counts.
- **10 local Chrome viewport/path combinations passed**: 320, 375, 768, 1024, and 1440px, at both root and `/iota-insights-website` paths. Checked overflow, images, every internal link/anchor, all four research disclosures, CSV downloads, privacy navigation, and keyboard/menu behavior.
- Two additional no-JavaScript checks passed. Desktop/mobile screenshots visually inspected. Latest chart subtitles explicitly show the poverty PPP year and temperature baseline.
- Local static builds succeed. Homepage, privacy, three CSV downloads, source notes, and footer logo each return HTTP 200 from the preview server.
- Preview: **http://127.0.0.1:8000/**. Start again if necessary with `.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory _site` after building. This binds only to the local machine.

### Missing content and scope boundaries
- Contact email, research collaboration email, social accounts/platform choices, and the proposed address require confirmation. They remain explicit editable placeholders; no account or email has been invented.
- Mission, hero text, category descriptions, and generated artwork are ready for user review. Illustrations are labeled as AI-assisted, not presented as photographs or research evidence.
- Research and About menu items currently link to matching homepage sections. Publications and People remain visibly inactive until their authorized development steps. No broken or empty future page is published.
- Research cards currently open homepage descriptions; Step 12 will replace those links with the dedicated category subpages. No Research or Publications page was developed in this step.
- The privacy page describes the local preview. Confirm contact details and hosting practices before public launch. This is not a launch-readiness certification.

No data fabricated, GitHub connection made, commits created, domain configured, or content published online. **Await user approval before Step 12.**

## Step 12: COMPLETE — Research and Publications

Completed December 12, 2026. This completion covers page implementation and verified behavior; it does not claim that factual research/publication content has been supplied. The Step 11 temporary navigation arrangements above are superseded by the routes below.

### Implemented
- Research index with four clickable, titled categories and descriptions, using the reference screenshot's spacious text grid, bold headings, thin accent rules, and serif descriptions.
- Dedicated subpages for Poverty, Hunger and Food Security, Climate and Sustainability, and Inequality, with category navigation, existing original illustrations, and links to area-filtered Publications.
- Category records grouped into Completed research, Ongoing research, Working papers, and In-press papers when populated. Draft entries and empty status groups are hidden; each unpopulated page displays one neutral empty-state message.
- Publications library with area/year/phrase filters, newest/oldest/title sorting, clear-filter control, live result counts, and URL-persisted filter state. Multiple research-area tags are supported without duplicate cards in the main list.
- Publication cards support title, ordered authors, year, journal, abstract, volume/issue/pages, citation text, DOI, external URL, and downloadable PDF where available. Citations use supplied fields only; optional missing links are omitted.
- Validation rejects incomplete public records, unknown categories/references, invalid statuses/DOIs, unsafe link protocols, and missing/invalid local PDFs. Drafts may remain incomplete and hidden.
- Homepage research cards now link directly to the category subpages. Research and Publications navigation is active. Shared branding, header, footer, accessibility conventions, and static GitHub Pages URL handling remain consistent.
- Editing instructions and technical decisions updated in CONTENT_GUIDE.md, README.md, TECHNICAL_DECISIONS.md, DESIGN_SYSTEM.md, and AGENTS.md.

### Verification
- **19 automated tests passed**, including four-status grouping, draft/optional-link suppression, publication fields/citation rendering, DOI and PDF URL handling, metadata validation, and the existing foundation/homepage data tests.
- **60 real-page browser checks passed**: six new routes × five widths (320, 375, 768, 1024, 1440px) × root/project base paths. Checked layouts, overflow, internal destinations, category links, empty states, and area preselection.
- Additional populated-catalog checks at both base paths passed for all four area filters, multi-area records, author/abstract phrase search, year/undated filters, combined no-result state, sorting/reset, query restoration, citations, DOI construction, related-publication links, status grouping, and a byte-verified PDF download.
- Populated tests use clearly synthetic fixtures in temporary directories only. They never modify real source content or the actual preview output. Real collections remain empty, and the preview was checked for fixture leakage.
- JavaScript-disabled checks passed: all available records and native disclosure controls remain usable, while nonfunctional filter controls are hidden. Desktop/mobile screenshots were visually inspected.
- Eight-page static builds succeed. All six new local preview routes return HTTP 200; root output is restored after project-path testing.

### Local review links
- Research: http://127.0.0.1:8000/research/
- Publications: http://127.0.0.1:8000/publications/
- Poverty: http://127.0.0.1:8000/research/poverty/
- Hunger and Food Security: http://127.0.0.1:8000/research/hunger-food-security/
- Climate and Sustainability: http://127.0.0.1:8000/research/climate-sustainability/
- Inequality: http://127.0.0.1:8000/research/inequality/

### Outstanding content and limits
- Genuine research entries, publication metadata, abstracts, DOI identifiers, external links, and permitted PDF files have not been supplied. The pages intentionally show no invented records; populated sections appear automatically when approved data is added.
- No actual publication DOI resolution or real paper/PDF content can be verified until those records exist. URL construction and local download behavior were tested with isolated fixtures, not presented as real publications.
- Existing contact/social placeholders, address confirmation, and pre-launch privacy review remain pending from Step 11.
- No new work on People/profile pages or standalone About was performed. No online publishing, GitHub connection, or commits occurred. **Await user approval before Step 13.**

## Step 13: COMPLETE — December 12, 2026

- Added `/people/` with dark Leadership (up to five) and white Research Team (up to ten), automatic responsive grids, photographs, linked names, designations and research interests. Shared navigation now activates People.
- Prepared nine blank unpublished records in `src/data/people.json`. Published, validated records automatically generate dedicated `/people/<id>/` pages from one reusable layout. Both card photographs and names link to the profile. Unpublishing and rebuilding removes the generated page.
- Profiles support biography paragraphs, affiliation/designation, research interests, Google Scholar, ORCID, LinkedIn, personal website, downloadable CV, selected publications and extra sections. Missing links, unused drafts and unpublished publications remain hidden; empty publication headings are omitted.
- Added validation for capacity, groups, required content, publication references, safe HTTPS links and local image/CV paths. Documented editing and publishing controls in CONTENT_GUIDE.md.
- Verification: 23 automated tests passed; Chrome checks passed at 320, 375, 768, 1024 and 1440 pixels for root and GitHub Pages project paths. Verified 150 individual profile visits, photo/name links, PDF downloads, draft suppression and no-JavaScript operation. Inspected desktop/mobile screenshots. Full-capacity synthetic test content existed only in temporary directories, never actual source collections or the live local preview.
- Local preview: http://127.0.0.1:8000/people/ (Leadership and Research Team sections). Individual profile URLs activate when factual records are populated and published locally.
- Outstanding content: real names, permitted portraits, designations, researcher-written biographies, affiliations, interests, verified optional links, CVs and publication selections. No researcher information was invented. Portrait crops and external destinations require review when supplied.
- No online publishing, GitHub connection, commits or Step 14 work. Await approval before Step 14.

## Step 14: COMPLETE — December 12, 2026

- Developed `/about/` with institutional introduction, mission, vision, objectives, research philosophy and interdisciplinary approach. The proposed wording derives from the supplied independent academic purpose and research scope, with no invented history, credentials, affiliations or partnerships.
- Highlighted all four research areas using shared category content and working subpage links. Activated standalone About in desktop/mobile navigation.
- Integrated editable general-inquiry and research-collaboration descriptions into the common footer, with optional confirmed email links, social URLs and the provisional location. The About collaboration button links to `#contact`. Unconfirmed emails remain null and visibly labeled; the Texas Tech address remains subject to confirmation without implying affiliation. Social confirmation messaging now disappears when all configured URLs are populated.
- Centralized page copy in `src/data/about.json`; common contact settings remain in `src/data/site.json`. Reused existing branding, layouts, typography and static URL handling; added no dependencies, external services or backend.
- Verification: 25 automated tests passed. Browser checks passed for five widths (320, 375, 768, 1024, 1440px) at root and project base paths, including navigation, all category links, contact anchor, internal destinations, overflow and asset loading. Shared footer checked on all ten current pages at both paths without JavaScript. Desktop/mobile screenshots inspected. Root build restored for local preview.
- Preview: http://127.0.0.1:8000/about/ and http://127.0.0.1:8000/about/#contact.
- Outstanding: owner review of draft institutional language; actual general/collaboration email addresses, social accounts and location confirmation. Email link rendering was tested with isolated reserved example addresses, not real contact information or email delivery. Existing researcher/publication content and pre-launch privacy review remain pending from earlier steps.
- Completion refers to implementation and local verification with the previously authorized contact placeholders. Nothing published online; no GitHub connection or commits. Step 15 has not started and requires user approval.

## Step 15: COMPLETE — December 13, 2026

Integrated and reviewed Home, Research, Publications, People and About; four research category pages; Privacy; and reusable profiles with temporary fixtures. Completion covers the current implementation and successful local testing, not populated academic content or launch authorization.

### Corrections
- Fixed header-logo and hero-card overflow under 200% text enlargement on narrow screens.
- Corrected social-placeholder accessibility semantics, darkened teal for contrast on mist, repaired Research heading hierarchy and removed an unnecessary Publications landmark.
- Added smaller responsive hero and logo delivery files; preserved original artwork and the supplied logo. Kept one hero image and existing visual identity.

### Verification
- 25 automated tests passed, including source hashes, every one of 235 plotted values/CSV rows, graph regeneration, publication metadata, safe routes and draft suppression.
- All five existing browser suites passed. Re-ran homepage, catalog, People and About functional suites after final fixes: category/navigation links, query filters/sorting/reset, disclosures, research status grouping, downloads, 150 individual profile visits and no-JavaScript behavior passed.
- Integrated audit passed 100 combinations (ten routes × five widths × two hosting paths), with no broken internal links/assets/fragments, failed images, detected JavaScript/HTTP errors, duplicate IDs or horizontal overflow, including 200% text reflow.
- 40 axe-core 4.10.3 scans returned zero violations for the selected WCAG A/AA and best-practice rules. Screenshots visually reviewed; automated tests do not certify full accessibility or every browser/device.
- Throttled local mobile test: 1.6 Mbps, 150ms latency, 4× CPU slowdown. Home LCP improved from 6.284s to 1.616s; About LCP 0.684s; measured CLS 0 on both. These are local laboratory samples, not live-user metrics.
- External source/provider/license links checked. NASA source/CSV verified with system curl after a local Python TLS limitation. Methods DOI redirects correctly, but Wiley presents an automated-access challenge; citation independently verified through NASA's bibliographic record. This limitation is documented, not misreported as a broken DOI.
- Confirmed static index/.nojekyll output and root/project-path compatibility against GitHub Pages documentation. No remote account connection, deployment, commits or publishing. Root local preview restored.

### Remaining content and review
Real research/publications/PDFs and researcher details/portraits/CVs remain absent; nine blank profile drafts stay hidden. Contact and collaboration emails, social URLs and provisional address need confirmation. Owner review of institutional language/illustrations and hosting-specific privacy wording remains required. No institutional affiliations or academic records were invented. See TESTING_REPORT.md for exact coverage and limits.

Final local review: http://127.0.0.1:8000/. Step 16 has not started and requires explicit approval.

## Homepage poverty evidence revision: COMPLETE — December 13, 2026

Per the latest request, retained only global poverty in Evidence in Perspective. Created an original shaded area chart and prominent evidence-based message inspired by the supplied screenshot, using existing verified World Bank/OWID values rather than its US mobility data. Wide/compact views plot all 33 annual observations and preserve citations, notes, accessible table and CSV download. Inequality and temperature graphs are no longer rendered; archived source material remains preserved. All other homepage sections are unchanged.

Verified 25 unit tests, ten homepage browser viewport/path combinations, desktop/mobile visual review, focused axe checks and 200% text reflow. Review at http://127.0.0.1:8000/#evidence. Step 16 remains unstarted; nothing published online.

Poverty feature styling correction completed: navy editorial area plot, direct percentage/year labels, no visible axes/gridlines, and tighter upper/lower text placement. Verified at five viewport widths with downloads, enlarged-text reflow and mobile/desktop accessibility checks. Other sections and all research data are unchanged.

## Historical and modern poverty extension: COMPLETE — December 13, 2026

User explicitly selected separate series with a definition break. Added the verified historical basic-needs reconstruction (1820–2018, 199 published annual estimates) alongside the modern $3/day, 2021 PPP series through 2024 (35 estimates). Kept each measure internally consistent and did not connect, convert, extrapolate or fill either series. Historical reconstruction is distinguished from survey-based aggregates; modern 2025–2026 nowcasts are excluded because 2024 is the latest adequately covered year in the verified release.

Sky-blue line/fading fill, approximately decennial actual-year labels plus endpoints, updated narrative/statistics, readable mobile horizontal scrolling for the long historical series, and separately downloadable tables/CSVs are implemented. Other homepage sections are preserved. Verified 25 automated tests, ten homepage viewport/base-path combinations, visual review and focused accessibility/200% text checks. Data provenance and definitions are documented in data/README.md. Step 16 remains unstarted.

## Research-area ordering revision: COMPLETE — December 13, 2026

Applied Poverty → Hunger and Food Security → Inequality → Climate and Sustainability throughout shared category cards, category navigation, publication filters/tags and editorial enumerations. Preserved category objects, images, descriptions and destinations; reordered the page manifest consistently. Built successfully and verified generated order on Home, Research, About, every category subpage, filters and publication tags.

## Research Areas / institutional description / footer revision: COMPLETE

Replaced the homepage research block with navy-backed equal image cards and white title panels, preserving original imagery, routes and category order. The exact owner-supplied institutional description follows on white immediately before the footer; no directors or individual researchers are mentioned. Contact email info@iotainsights.org and collaboration emails collaboration@iotainsights.org / research@iotainsights.org are now active mailto links site-wide. Address updated as supplied, including department, university and 2500 Broadway St, Lubbock, TX 79409, USA. These are owner-provided details, not independently verified mailbox delivery or location.

Verified 25 tests, five viewport widths, equal dimensions, all four destinations, exact description, shared footer across ten routes, axe checks and 200% text reflow. Social links remain placeholders. Local preview: http://127.0.0.1:8000/#research. No publishing or Step 16 work.

### Main-page banner refinement — COMPLETE
Research, Publications, People and About now have full-width themed illustrated banners at roughly half homepage hero height. Existing writing retained; no new copy or links. Four-size browser checks and existing search/anchor checks passed. No publishing or Step 16 work performed.

## December 27, 2026 — Visitor counter

**Local implementation: COMPLETE. External activation and deployed verification: PENDING owner approval.**

Cloudflare Worker/D1 source, migration and deployment configuration are prepared but disabled. The static site includes the optional tracking script on all pages only when configured; About alone displays the code after copyright. Sessions deduplicate across navigation, refreshes and shared-origin tabs; inactivity timeout is 30 minutes. Previous/current years use six-digit minimum counts and America/Chicago boundaries, with permanent aggregate records and no fabricated history. Privacy policy updated. Tests cover real SQL and Worker behavior, rollover, retained history, browser integration and responsive placement. Setup, security limitations, backup/retention and activation checklist: `backend/visitor-counter/README.md`. No Step 16 work or publishing authorized/performed.

### Counter activation status — December 27, 2026

Owner approval received. Local Wrangler installed, deployment dry run and local D1 migration passed. Added an entry module exposing only the Cloudflare handler after the native runtime rejected test-helper exports. Native runtime now starts. Two browser OAuth attempts timed out without an authorization code; external activation is blocked on Cloudflare sign-in, not further project permission. No remote resources created; website configuration remains disabled. Reusable CLI wrapper: `sh scripts/cloudflare-counter.sh`.

## December 29, 2026 — Visitor counter activation: COMPLETE

Cloudflare authorization succeeded. Created the private D1 database and deployed the counter Worker at `https://iota-visitor-counter.iota-visitor-counter.workers.dev`; activated the frontend configuration and updated the privacy policy. The About footer now visibly renders the live previous/current-year code after copyright, with six-digit totals. No historical or test visitor counts were seeded.

Local preview origins have read-only API access and do not add sessions; actual visits will be recorded across published website pages on the approved production origins. Verified real deployed HTTPS/CORS, preview write rejection, bot exclusion, native Cloudflare runtime persistence and deduplication, rollover/history tests and mobile About-only rendering. Fixed Cloudflare entry exports and correctly treated bot score zero as uncomputed. Setup/maintenance documentation updated. Only the counter backend is online; website publication and Step 16 remain unstarted.


## December 29, 2026 — Four-digit counter display: COMPLETE

Changed the About counter display to four-digit minimum counts after each two-digit year: `A250000C260000G`. Added script cache versioning and rebuilt the local site. Stored totals, backend counting, rollover and About-only placement remain unchanged. Counts above 9999 expand without truncation.

## December 29, 2026 — Counter relocated beneath social icons

Moved the About-only visitor counter from the copyright row to the former social-links notice position. Removed “Social links to be confirmed.” from the common footer. Four-digit count format, counting behavior and small white text are preserved; no backend changes required.

## December 30, 2026 — Leadership: Monishankar Sarkar

Added Monishankar Sarkar as Director, Iota Insights, with the exact owner-supplied biography and a linked individual profile. No portrait was provided or found: explicitly marked photo_pending and omitted the image/empty sidebar. Existing team entries and their order are preserved. Portrait remains outstanding.

## December 30, 2026 — Leadership portrait added

Added the owner-supplied Monishankar Sarkar portrait to the Leadership card and individual profile. Cleared the pending-photo flag, retained the original attachment, and preserved the biography and existing team entries.

## December 30, 2026 — Subrata Paul leadership profile

Added Subrata Paul as Data Science Advisor, Iota Insights after Monishankar Sarkar in Leadership. Included the supplied portrait and biography once (duplicate paragraph omitted). The supplied URL is Google Scholar and is rendered as a matching Scholar capsule; no ORCID was supplied or invented.

## December 31, 2026 — Joydeb Garai leadership profile

Added Joydeb Garai as Co-Director, Iota Insights after Subrata Paul in Leadership, with the supplied biography, ORCID and Google Scholar search link. Decoded the supplied HTML ampersands in the Scholar URL. Photo remains pending; no placeholder portrait or unsupplied information added.

## December 31, 2026 — Joydeb Garai portrait added

Added the supplied portrait to Joydeb Garai’s Leadership card and individual profile, cleared the pending-photo flag and preserved his biography and academic links.

## December 31, 2026 — Leadership card sizing

Reduced Leadership cards to a maximum width of 18rem while retaining larger desktop portraits than the Research Team. Removed leadership name underlines, reduced body padding and tightened name/designation spacing. Research Team and individual profile styles remain unchanged.

## December 31, 2026 — Fourth Leadership profile

Added Fahmida Akter Oni, Co-Director, Iota Insights as the fourth Leadership member. Included the supplied portrait, exact biography, ORCID and Google Scholar capsules, preserving existing card sizing and team order.


### December 31, 2026 — Leadership row sizing
Reduced Leadership cards to a maximum of 17rem and arranged four equal columns on desktop, two on tablet and one on mobile. Preserved portraits, profile links, name styling and Research Team layout.


### December 31, 2026 — Smaller Leadership portraits
Reduced Leadership card and portrait width from 17rem to 15.5rem, retaining four desktop columns and responsive wrapping.


### December 31, 2026 — LinkedIn social link
Connected the shared footer LinkedIn logo to https://www.linkedin.com/company/iota-insights/ on all website pages.

## Final pre-deployment audit — December 31, 2026

Audit complete; Step 16 remains **NOT STARTED — awaiting owner approval**.

Verified 21 routes, 11 profiles, 18 unique publications, 26 unit tests, 210 responsive/internal-link checks at both hosting paths, 84 axe scans with zero violations, current UI interactions and counter tests. Fixed enlarged-text profile overflow, nested profile landmarks and category publication anchors. Hidden unavailable social icon; unused assets and unpublished records moved to excluded local archives. Repository/website output scanned and private-file exclusions expanded. README.md and TESTING_REPORT.md now describe the current site and verification commands.

Outstanding launch items: GitHub Pages/custom-domain/HTTPS configuration; no MX response, so configure and verify the three email inboxes; manually confirm automated-access-blocked ORCID/publisher/Scopus links; optimize large portrait files for mobile loading (largest-profile lab LCP about 41 seconds). Research project records and one incomplete publication remain unavailable and are not fabricated. Counter backend is already active and tested read-only; update its origin allowlist only if choosing a different launch hostname.

A before-cleanup local backup is saved under `.local-backups/`; final source backup and local Git checkpoint/bundle accompany this audit. No upload, publication or external configuration change authorized/performed.


## December 31, 2026 — Local audit follow-up
Completed portrait delivery optimization for all eleven profiles and People cards. The slowest tested profile improved from about 40.8 seconds to 1.9 seconds on the same throttled mobile network; original photos and existing layout preserved. The 26 unit tests, current UI integration checks and 48 focused portrait/path/accessibility checks pass with zero axe violations. Updated content instructions describe separate profile/card assets.

Local readiness fixes are complete. Step 16 scope/destination remains awaiting clarification: GitHub repository, email provider/inboxes, domain/HTTPS configuration and any changed counter origin. Restricted external links still require manual confirmation; unavailable research content remains omitted. No upload, publication or external service changes.


## Step 16 authorization — December 31, 2026
Owner authorized GitHub repository setup for `Monishankar365/iota-insights`, GitHub Actions and free GitHub Pages. Request explicit approval before public upload or publication. Create the repository privately and empty during preparation where access permits. Custom-domain connection and Step 17 remain unauthorized. Mark Step 16 COMPLETE only after deployment and live verification succeed.


### Step 16 preparation results
Target: `Monishankar365/iota-insights`; intended URL `https://monishankar365.github.io/iota-insights/`. Local remote and manually gated Actions workflow prepared. Verified 27 unit tests and 21 pages / 75 public files at the exact project prefix. Prepared the counter origin update locally only. See DEPLOYMENT.md for the source/publication approval scope. Remote repository creation, upload, Pages activation and live verification remain pending; Step 16 is not COMPLETE.

All 42 final desktop/mobile route checks passed at the exact `/iota-insights/` prefix; the root local preview was restored.

GitHub authentication completed as `Monishankar365`; `Monishankar365/iota-insights` was created and verified as an empty private repository. Local origin is connected. No source uploaded and no Pages publication. Awaiting explicit public-upload/publication approval; Step 16 remains IN PROGRESS.

Owner explicitly approved public upload/publication and the counter-origin update. The existing Worker was updated to allow `https://monishankar365.github.io` (version `728be308-f93f-431a-97ed-4a853e483c80`) without database or DNS changes. GitHub workflow permission is being authorized before source upload.

Following owner approval, the repository was made public and GitHub Actions configured with read-only token defaults, GitHub-owned actions and main-only Pages environment deployment. The counter origin update passed live GET/CORS and OPTIONS checks without adding visits. Source push and Pages launch are waiting on GitHub workflow-scope authorization; no custom-domain change.


## Step 16: COMPLETE — December 31, 2026

Published with explicit owner approval at https://monishankar365.github.io/iota-insights/.
Repository: https://github.com/Monishankar365/iota-insights.
Successful deployment: https://github.com/Monishankar365/iota-insights/actions/runs/53080988165
(deployed website commit `86f9c40c565c4969aa23d3022e5a7d4cc84e0744`).

Verified 21 live routes at mobile and desktop widths (42 checks), image decoding, navigation, publication search, no horizontal overflow or JavaScript errors, and 42 axe scans with zero reported violations. All 27 unit tests and the project-path artifact validation passed. Live counter GET/CORS and POST preflight passed; About-only display was verified using live totals with the browser visit request intercepted, so testing added no production visits. Session writes, deduplication and annual rollover were tested separately with isolated data.

GitHub Pages uses HTTPS and the manually gated Actions workflow; only `_site/` is deployed. The reviewed source excludes credentials, confidential local archives, backups and tool/database state. The Cloudflare origin update is active without resetting historical records. No custom domain or DNS changes were made; Step 17 has not started.

Remaining independent items: configure/verify contact email delivery (no MX found during the audit), manually confirm external ORCID/Scopus/publisher links that block automated access, and supply missing research-project content when available. These do not block the verified GitHub Pages launch. Browser coverage is Chrome; automated accessibility results do not replace manual assistive-technology review.


## Step 17: IN PROGRESS — approved; DNS configuration pending

Prepared the Actions build and artifact check for the custom-domain root path. Nothing uploaded or changed externally for Step 17. Existing live GitHub Pages deployment remains intact. Root-path artifact verification is required before publication.

DNS read-only inspection: Porkbun nameservers; apex resolves to 207.207.210.107 and 207.207.210.229; www CNAME is pixie.porkbun.com. No apex AAAA/MX/TXT/CAA answers were observed. Public queries do not enumerate the complete zone: review/export the provider's full record list before edits and preserve unrelated records.

Proposed changes, pending explicit approval:
1. Set GitHub Pages custom domain to iotainsights.org (before pointing DNS at GitHub).
2. Publish the root-path build through the existing gated Actions workflow.
3. At Porkbun, replace only the apex parking/forwarding record(s) responsible for the existing A answers with four A records: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153. Host is blank for the apex in Porkbun (often shown as @). Inspect whether the current provider entry is an ALIAS before replacing it; do not add conflicting records.
4. Replace only www CNAME pixie.porkbun.com with monishankar365.github.io (no scheme, repository name or path). Keep nameservers and unrelated mail/TXT/verification/subdomain records unchanged. Do not add wildcard records.
5. After DNS and certificate provisioning succeed, enforce HTTPS. With iotainsights.org as the configured custom domain, GitHub redirects www to the apex automatically.
6. Verify apex/www HTTP and HTTPS redirects, certificate validity, all 21 routes, images, navigation, search, mobile layout and read-only counter integration. Both domain origins are already allowed by the counter.

DNS changes and GitHub certificate issuance can each take up to 24 hours. Step 17 becomes COMPLETE only after live verification. Step 18 is not authorized. DNS provider access is not connected; the owner can apply these exact records in Porkbun after approval and GitHub configuration. Never share passwords or API keys in chat.

Reference: https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site


### Approved Step 17 execution
Owner approved domain, DNS and deployment changes. GitHub Pages now has custom domain `iotainsights.org`. The root-path build passed 27 tests and artifact verification (21 pages, 75 files). HTTPS certificate is not yet issued; DNS still needs owner changes at Porkbun. Account-level ownership verification requires the TXT challenge from https://github.com/settings/pages (Add a domain). Keep that TXT record permanently. No unrelated DNS records were edited; no provider access is connected. Step 17 remains IN PROGRESS pending DNS, ownership verification, certificate and live checks; Step 18 is not started.


## Step 17 verification — December 31, 2026: certificate pending

Owner reports DNS changes and ownership verification complete. Independently confirmed:
- Cloudflare (1.1.1.1) and Google (8.8.8.8) DNS return all four GitHub A records and www CNAME monishankar365.github.io.
- GitHub reports protected_domain_state=verified; the ownership TXT record resolves publicly.
- Custom-domain deployment 53083217295 succeeded at commit 8d71098.
- GitHub DNS health reports both domains valid and HTTPS-eligible, without a CAA error.
- HTTP apex returns 200; HTTP www returns 301 to the apex.
- All 75 deployed files, including all 21 HTML pages, exactly match the validated root-path build over HTTP. No test traffic was sent to the visitor-counting API.

NOT COMPLETE: GitHub has not yet exposed an issued custom-domain certificate. TLS validation fails for apex and www with a hostname mismatch; https_enforced remains false. Automatic approval review correctly prevented a premature enforcement attempt. No enforcement change occurred. Chrome's HTTP navigation was blocked by the client; no successful custom-domain browser/interaction/accessibility run is claimed. The HTTPS test runner now accepts the approved custom domain and must be rerun when TLS is valid. Existing Step 16 browser results remain historical, not a substitute for final custom-domain verification.

Next: recheck certificate provisioning (GitHub allows up to 24 hours after DNS changes). Once valid on both hosts, enable https_enforced, test HTTP/HTTPS www redirects and all live pages/interactions/counter with tests.deployed_browser, then mark Step 17 COMPLETE. No further DNS edits are currently indicated. No unrelated/email records or Step 18 settings were changed.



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
