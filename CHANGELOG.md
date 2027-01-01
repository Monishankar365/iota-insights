# Changelog

## Step 18: COMPLETE — January 1, 2027

Live site: https://iotainsights.org/. Owner confirmed successful Google Search Console domain ownership verification, sitemap submission and discovery of all 21 pages. This account-side result is owner-confirmed; the agent independently verified the public sitemap, robots and metadata. Discovery is not a guarantee that every page is indexed or ranked.

Final verification: 30 unit tests; artifact validation; 42 live page checks across 375px/1440px; 42 axe scans with zero violations; publication search/reset, mobile keyboard navigation, image loading and About-only counter display. All 77 deployed public files exactly match the tested build over HTTPS. Canonicals, social metadata and safely serialized JSON-LD are valid on all 21 pages. Visible HTML bodies were preserved by the SEO change.

Security checks: GitHub ownership remains verified, HTTPS enforced, and HTTP/www redirects preserve page paths. Scanned 150 tracked files for excluded private paths and common credential patterns with no findings; no insecure HTTP references were found in rendered markup. The isolated Worker/SQLite suite passed parallel deduplication, inactivity, two annual rollovers, history retention, bot/origin/input/rate controls. Production test visits were blocked. These checks are scoped verification, not a penetration test or guarantee against every vulnerability.

Final uncached mobile Chrome lab samples (375px, 150ms latency, 200KB/s download, no CPU slowdown): Home LCP 1.556s / CLS 0; Publications LCP 2.572s / CLS 0.065; Subrata Paul profile LCP 1.800s / CLS 0. Results are lab samples rather than field Core Web Vitals; the Publications sample is slightly above the 2.5-second LCP target. No redesign or content alteration was made.

The prior complete external-link check returned 26 HTTP 200 responses, including supplied social links. Thirteen destinations (11 ORCID, Scopus, one Wiley chapter) restrict automated access; they remain unmodified and cannot be certified by this audit. This is a documented third-party verification limitation, with no confirmed missing internal file or broken internal link.

Final source archive, Git bundle and SHA-256 checksums are saved locally under .local-backups/step18-final-2027-01-01*. Backups and test reports remain excluded from public Git. Email configuration is excluded. Step 19 has not started and requires owner approval.

## Step 17: COMPLETE — January 1, 2027

Canonical live website: https://iotainsights.org/.

Domain ownership is verified by GitHub and the retained DNS TXT challenge. Apex A records and www CNAME propagated to public resolvers. GitHub's documented remove/re-add procedure restarted stalled certificate provisioning; the resulting certificate is approved for both iotainsights.org and www.iotainsights.org (reported expiry April 1, 2027). Normal TLS validation passed on both names before HTTPS enforcement was enabled. GitHub now reports https_enforced=true.

Verification passed: 12 HTTP/HTTPS apex/www destination and path-preserving redirect checks; all 75 deployed files match the validated build over HTTPS; 21 routes at 375px and 1440px (42 checks); 42 axe scans with zero violations; images, publication search/reset and mobile keyboard navigation; no JavaScript errors or page overflow; 27 unit tests and artifact validation. Counter CORS/preflight and About-only display passed using live read-only totals, with production visit writes intercepted. The displayed year pair is 2026/2027; no historical counts were fabricated. Chrome coverage and automated accessibility limits still apply.

The successful root-domain deployment is run 53083217295, website commit 8d71098. No site-content changes were required for certificate recovery. DNS edits were performed by the owner; this agent changed no DNS/email records. Keep the ownership TXT record and GitHub Pages DNS records. GitHub manages certificate renewal. Email delivery and external academic links that block automated access remain separate follow-up items from the earlier audit.

Documentation and local Git backup updated. Step 18 has not started and requires owner approval.

## Step 16: COMPLETE — December 31, 2026

Published with explicit owner approval at https://monishankar365.github.io/iota-insights/.
Repository: https://github.com/Monishankar365/iota-insights.
Successful deployment: https://github.com/Monishankar365/iota-insights/actions/runs/53080988165
(deployed website commit `86f9c40c565c4969aa23d3022e5a7d4cc84e0744`).

Verified 21 live routes at mobile and desktop widths (42 checks), image decoding, navigation, publication search, no horizontal overflow or JavaScript errors, and 42 axe scans with zero reported violations. All 27 unit tests and the project-path artifact validation passed. Live counter GET/CORS and POST preflight passed; About-only display was verified using live totals with the browser visit request intercepted, so testing added no production visits. Session writes, deduplication and annual rollover were tested separately with isolated data.

GitHub Pages uses HTTPS and the manually gated Actions workflow; only `_site/` is deployed. The reviewed source excludes credentials, confidential local archives, backups and tool/database state. The Cloudflare origin update is active without resetting historical records. No custom domain or DNS changes were made; Step 17 has not started.

Remaining independent items: configure/verify contact email delivery (no MX found during the audit), manually confirm external ORCID/Scopus/publisher links that block automated access, and supply missing research-project content when available. These do not block the verified GitHub Pages launch. Browser coverage is Chrome; automated accessibility results do not replace manual assistive-technology review.

## December 29, 2026 — Visitor counter activation: COMPLETE

Cloudflare authorization succeeded. Created the private D1 database and deployed the counter Worker at `https://iota-visitor-counter.iota-visitor-counter.workers.dev`; activated the frontend configuration and updated the privacy policy. The About footer now visibly renders the live previous/current-year code after copyright, with six-digit totals. No historical or test visitor counts were seeded.

Local preview origins have read-only API access and do not add sessions; actual visits will be recorded across published website pages on the approved production origins. Verified real deployed HTTPS/CORS, preview write rejection, bot exclusion, native Cloudflare runtime persistence and deduplication, rollover/history tests and mobile About-only rendering. Fixed Cloudflare entry exports and correctly treated bot score zero as uncomputed. Setup/maintenance documentation updated. Only the counter backend is online; website publication and Step 16 remain unstarted.

## December 27, 2026 — Aggregate visitor counter (local implementation complete)

- Replaced the About-only fixed placeholder with a dynamic, initially hidden code after copyright: ` | A[YY][six digits]C[YY][six digits]G`. Other pages track sessions when enabled but contain no visible counter. Existing layout and typography preserved.
- Added a disabled-by-default Cloudflare Worker/D1 backend, transactional deduplication, known-bot filtering, origin allowlist, bounded input, edge rate limiting, permanent annual aggregates and daily temporary-session cleanup.
- Shared first-party session token prevents refresh/navigation duplicates and expires after 30 minutes of inactivity. Server-side America/Chicago year boundaries roll over automatically; active sessions stay in their start year. No historical traffic seeded or inferred.
- Added privacy disclosure, DNT/GPC handling, failure hiding, configuration and backup instructions in backend/visitor-counter/README.md. Frontend and backend remain disabled; no accounts/services activated or publishing performed.
- Verification: real Worker JavaScript with SQLite; browser integration with isolated SQLite adapter, refresh/navigation/shared-tab counts, About-only placement and 320/375/768/1440px reflow; root and GitHub project-path builds. Cloudflare runtime/deployment verification remains pending approved activation.

## December 13, 2026 — Research Areas and footer redesign: COMPLETE

- Renamed the homepage section Research Areas; created four equal clickable image cards on navy with white serif title panels. Retained all original illustrations, category destinations and the requested order.
- Added the exact owner-supplied institutional description, centered on white directly before the common footer. Removed duplicate homepage category disclosures; descriptions remain on research pages.
- Activated supplied info, collaboration and research email links across all pages. Updated the multiline address with the supplied department, university, street and postal details; emphasized the street line and removed the earlier address-confirmation notice. Social placeholders remain.
- Updated dependent About/privacy contact wording and editable schema documentation. No additional affiliation claims or researcher names were added.
- Passed 25 automated tests and five-width browser checks for equal card sizes/order, links, exact institutional text, shared footer across all ten routes, accessibility and 200% text reflow. Nothing published online.

## December 13, 2026 — Research-area order updated

- Applied Poverty → Hunger and Food Security → Inequality → Climate and Sustainability site-wide through shared category data and matching editorial lists.
- Preserved images, descriptions, URLs and functionality. Verified built page order, filters and publication tags.

## December 13, 2026 — Historical and modern poverty extension: COMPLETE

- At the user's explicit choice, displayed two independent series with a clear definition break: Moatsos basic-needs historical reconstruction (1820–2018) and World Bank/OWID $3/day, 2021 PPP estimates (1990–2024). No joined line or implied PPP equivalence.
- Preserved historical CSV/metadata snapshots; plotted all 199 published historical percentages and 35 modern estimates. Excluded 2025–2026 nowcasts; performed no extrapolation, imputation or conversion.
- Added sky-blue lines and fading fills; labeled actual decennial observations and endpoints. Long historical plot scrolls on narrow screens to keep labels readable. Updated editable headline, statistics, descriptions and methodological distinction; moved detailed attribution into expandable notes.
- Passed 25 automated tests, ten homepage viewport/base-path checks and focused mobile/desktop accessibility, scrolling and 200% text tests. Retained data tables/CSV downloads and other homepage sections.
- Local review: http://127.0.0.1:8000/#evidence. No online publishing or Step 16 work.

## December 13, 2026 — Poverty feature styling correction

- Changed the area chart and highlighted section label to IOTA navy/slate colors.
- Removed visible percentage/year axes and gridlines; placed percentage/year pairs next to selected data markers.
- Tightened the relationship between upper text, plot and lower narrative. Preserved all data, citations, downloads and other page sections.
- Passed 25 automated tests, five-width browser checks, data download checks, 200% text reflow and focused mobile/desktop accessibility scans. Reviewed desktop/mobile screenshots.

## December 13, 2026 — Homepage poverty evidence revision: COMPLETE

- Replaced the three-chart Evidence in Perspective layout with one large responsive global-poverty area chart, following the user's latest screenshot direction.
- Added original editable headline and interpretation based on verified 1990–2022 values; retained all 33 observations, the zero-based scale, citation, notes, accessible table and CSV download. No mobility figures or claims from the reference were copied.
- Removed inequality and temperature graphs from homepage rendering; preserved their source data and generated assets for archival/reproducibility purposes.
- Preserved all other homepage sections. Verified unchanged markup outside the evidence section, 25 unit tests, ten homepage viewport/base-path combinations and focused mobile/desktop axe and 200% text checks. Visually inspected both new chart layouts.
- Updated project/design/content documentation. Local review: http://127.0.0.1:8000/#evidence. No online publishing or Step 16 work.

## December 13, 2026 — Step 15: COMPLETE

- Reviewed all five main pages, four category subpages, Privacy and reusable profile/catalog systems; verified source data, citations, assets, navigation and downloads.
- Fixed enlarged-text overflow, social-placeholder semantics, teal contrast, Research heading order and Publications landmark structure.
- Optimized responsive hero/logo delivery while preserving originals; throttled local Home LCP improved from 6.284s to 1.616s, with zero measured layout shift.
- Passed 25 unit tests, all existing browser suites and final feature regressions, 100 full-site viewport/path/reflow combinations and 40 axe scans with zero detected violations. Verified temporary populated fixtures, filters, downloads and no-JavaScript operation.
- Added TESTING_REPORT.md and reproducible site_audit.py, updated maintenance/design/asset documentation and project status. Recorded missing factual content and the publisher's automated-access restriction for the verified NASA methods DOI.
- Static GitHub Pages compatibility checked locally; preview restored at http://127.0.0.1:8000/. No publishing, GitHub connection or commits. Step 16 requires approval.

## December 12, 2026 — Step 14: COMPLETE

- Added the responsive About page with introduction, mission, vision, objectives, research philosophy, interdisciplinary approach and four linked research areas.
- Activated About navigation and added an About-to-footer contact link. Centralized general-inquiry/collaboration descriptions and retained confirmed-email support, editable social links and the provisional location. No institution or contact facts invented.
- Kept institutional wording as proposed copy for owner review. Actual contact emails/social URLs remain unconfirmed placeholders; address confirmation is still required.
- Passed 25 automated tests and ten About browser viewport/base-path combinations. Verified navigation, category/contact links and the shared footer across all ten current pages at both paths without JavaScript. Inspected mobile/desktop screenshots.
- Updated project plan, editing guide, design/technical documentation, README and agent instructions. Local preview: http://127.0.0.1:8000/about/.
- No online publishing, GitHub connection, commits or Step 15 work. Await explicit approval before Step 15.

## December 12, 2026 — Step 13: COMPLETE

- Implemented People with navy Leadership and white Research Team sections, capacities of five and ten, responsive cards, research interests and clickable photographs/names.
- Added nine blank unpublished researcher drafts and automatic dedicated profile generation with all requested biography, affiliation, academic/social link, CV and publication fields. Drafts, unavailable links and empty publication headings are suppressed.
- Added content/asset validation and documented the single-record editing workflow. Rebuilding removes profiles that are unpublished.
- Verified 23 automated tests and ten Chrome viewport/base-path combinations, including 150 profile visits, CV downloads, name/photo links and no-JavaScript behavior. Reviewed desktop/mobile screenshots; all populated fixtures were temporary and never entered the real preview.
- Updated PROJECT_PLAN.md, editing/technical/design guides, README and AGENTS.md. Preview: http://127.0.0.1:8000/people/.
- Real researcher information and portraits remain pending; nine draft profiles stay hidden. No fabricated researcher information, publishing, GitHub connection, commits or Step 14 work. Await approval before Step 14.

## December 12, 2026 — Step 12: COMPLETE

- Added the Research index, four dedicated category subpages, and Publications using shared branding/layouts. Activated Research/Publications navigation and connected homepage research cards to their subpages.
- Implemented status-grouped research records and area-specific publication links. Empty status groups, drafts, unpopulated entries, and unavailable publication links remain hidden.
- Added publication area/year/phrase filters, sorting, reset, live counts, and shareable filter URLs; preserved access to records without JavaScript.
- Added citation/abstract displays, optional journal/volume/issue/pages, DOI/external/PDF links, and centralized validation for public records, references, safe URLs, and local PDFs.
- Verified 19 automated tests, 60 real-page viewport/base-path checks, populated-catalog interactions using temporary synthetic fixtures, no-JavaScript access, visual screenshots, and HTTP 200 preview responses.
- Kept real research/publication collections empty because genuine records and permitted PDFs have not been supplied. No synthetic records entered the actual site or preview.
- Updated the project plan, editing guide, technical/design documentation, README, and agent instructions. Local review: http://127.0.0.1:8000/research/ and http://127.0.0.1:8000/publications/.
- No publishing, GitHub connection, commit, or Step 13 development. Await approval before Step 13.

## December 12, 2026 — Step 11: COMPLETE

- Built the homepage with the supplied-logo header, required navigation, one full-width original hero, three editable linked overlays, What We Do, and four illustrated research-area links.
- Added historical poverty (World Bank/OWID), global inequality (WID/OWID), and temperature (NASA GISTEMP) charts from frozen source snapshots. Included citations, definitions, version/access metadata, data tables, downloadable CSVs, source hashes, and an offline reproduction script. No fabricated data or missing-year imputation.
- Completed the common dark footer with a generated white logo variant, original social placeholder icons, institutional description, editable contact/collaboration fields, provisional address, copyright, and a working local-preview privacy page.
- Used on-page research descriptions and Research/About navigation anchors while future pages remain undeveloped. Publications/People navigation labels remain inactive. Excluded Updates and In the News.
- Preserved original assets and recorded image-generation prompts/provenance; optimized delivered images. Updated content, design, technical, and preview documentation.
- Verified 12 automated tests, ten viewport/base-path browser combinations, two no-JavaScript checks, visual screenshots, and HTTP 200 responses from the local preview at http://127.0.0.1:8000/.
- Contact/social details and address confirmation remain pending. Steps 12–14 remain pending; no Step 12 development, GitHub connection, commit, or online publishing occurred. Await user approval before Step 12.

## December 12, 2026 — Step 10: COMPLETE

- Selected Python/Jinja2 static generation with editable JSON, reusable HTML layouts, modern CSS, and pinned local build dependencies; no server runtime is needed on GitHub Pages.
- Established the navy/teal visual system, typography, spacing, responsive grids, accessible navigation, and reusable header/footer, research, publication, and researcher-profile templates.
- Added a separate local component preview, draft/link safeguards, project-path URL support, and `.nojekyll` output.
- Added setup, architecture, design, content-editing, and asset-credit documentation; updated AGENTS.md and DESIGN_REFERENCES.md to reflect the selected foundation.
- Verified eight automated tests and ten local Chrome viewport/base-path combinations; inspected desktop/mobile screenshots and confirmed static build output.
- Preserved original logo and empty factual-content collections. Public page development, white logo variant, imagery, charts, and full content remain for Steps 11–14.
- No GitHub connection, commit, or publishing. Step 11 awaits user approval; Step 15 remains approval-gated.

## December 12, 2026 — Steps 10–14 implementation audit

- Reviewed prior instructions, reference and screenshot guidance, logo review, project documentation, and the full workspace file inventory excluding Git internals.
- Confirmed that only documentation, the supplied logo, and `.DS_Store` exist; no website code, content datasets, or build configuration is present.
- Marked Step 10 (technology/architecture/visual identity), Step 11 (Home/shared layout), Step 12 (Research/Publications), Step 13 (People/profiles), and Step 14 (About/footer contacts) as PENDING in PROJECT_PLAN.md, with remaining work for each.
- Recorded that responsiveness, functionality, and GitHub Pages compatibility cannot yet be verified. Step 09 remains a completed requirements review, not completed development.
- Preserved the requirement for explicit approval before Step 15. Updated documentation only; no implementation, installations, commits, or publishing.

## December 12, 2026 — Step 09: COMPLETE

- Reviewed Steps 8.1 and 8.2 against AGENTS.md, PROJECT_PLAN.md, and DESIGN_REFERENCES.md.
- Rechecked access to the Opportunity Insights reference website and reviewed the three conversation screenshots and supplied IOTA logo.
- Verified documentation of navigation, homepage, research categories and subpages, publication fields/filtering, People layouts, reusable profiles, footer, responsiveness, GitHub Pages compatibility, licensing, and factual-content safeguards.
- Updated PROJECT_PLAN.md with the review results, asset accessibility, interpretation of unused profiles, and pending content and design decisions.
- Recorded that detailed About-page content, real researcher/publication records, verified graph data, imagery, and confirmed contact details remain pending without blocking initial development.
- Marked Step 09 complete for requirements review only. No website code, installations, commits, asset edits, or publishing were performed.

## 2026-12-20 — Supplied publications
- Added 13 owner-supplied bibliography records with regular-weight author names and available DOI links. No missing abstracts or PDFs invented.
- Enabled cross-listing under all assigned research areas with unique HTML anchors; page search counts distinct matching titles.
- Confirmed Garai author spelling against https://spaul-genetics.github.io/publication/sarkar-2024-climate/ and Nasreen/chapter DOI against https://www.banglajol.info/index.php/SSR/article/download/79125/51704/216489 . Other metadata transcribed from supplied screenshots.
- Preserved the supplied 2017 citation year for the coastal-disaster chapter, whose supplied citation also says December 2016; owner confirmation remains needed.

## 2026-12-20 — Additional bibliography comparison
Added five previously unlisted publications; 18 unique published records total. Saved Women, Employment and Inequality as an unpublished draft pending clarification of the screenshot’s author list. Skipped existing titles and the abbreviated water entry (apparent duplicate of the water-insecurity chapter). Existing metadata and compact formatting retained.

Verification sources: University of Denver https://digitalcommons.du.edu/etd/2174/ (2023 thesis); Khulna University https://kus.ku.ac.bd/kustudies/article/download/455/730/851 (2006 air-pollution paper); Bangladesh Economic Association https://bea-bd.org/assets/articlesPhoto/Page_20230214163525.pdf (2018 ethics paper); University of Dhaka https://www.du.ac.bd/index.php/faculty/faculty_details/IDMVS/2102 (2017 industrial by-product paper); Jagannath University https://jnu.ac.bd/journal/assets/pdf/2_1_532.pdf (2014 globalization paper). No inferred DOI or missing author information added.

## 2026-12-20 — Research image backgrounds
Added four original photographic illustrations behind clickable Research category titles, with navy gradient overlays and retained descriptions. Poverty image has no pointing gesture. Maintained category order and homepage images. Browser checks passed for four image loads, four category destinations, and no horizontal overflow at 320, 375, 768 and 1440px; screenshots reviewed at mobile size.

## 2026-12-20 — Use sketches of supplied references
Replaced Research category photographic generations with four pencil/charcoal transformations of the user's original references. Corrected the poverty transformation to use the two-child reference and remove the pointing gesture. Preserved titles, descriptions, destinations and homepage images. All four sketch images and links verified at 320, 375, 768 and 1440px, with no horizontal overflow. Prompts, source references and asset provenance recorded in IMAGE_PROMPTS.md and ASSET_CREDITS.md.

## 2026-12-20 — Research Team
Added five supplied portraits and names in owner order, regularized Research Fellow spelling, and implemented equal portrait frames with five profiles per desktop row. Names and photos link to basic profiles with no invented biography, affiliation or interests. Saved Sajia Tonny as an unpublished sixth entry because her portrait was not attached. Preserved Leadership and unused profile drafts.

## 2026-12-20 — Themed page banners
Added four original illustrated banners to Research, Publications, People and About, preserving existing introductions, text and links. Shared full-width layout is 320px tall on desktop (approximately half the homepage hero); height adapts to content on mobile. Existing Publications search remains in its banner. Verified all images load, no horizontal overflow at 320/375/768/1440px, no new banner links, and functioning publication search and section anchors. Prompt set and asset paths recorded in IMAGE_PROMPTS.md.

## December 27, 2026 — Backend activation preparation

Owner approved external counter activation. Installed project-local Wrangler 4.177.0 and pinned dependencies; deployment dry run and local D1 migration passed. Cloudflare browser authorization remains pending (first attempt timed out). No external resources created and no website published.

### Counter activation status — December 27, 2026

Owner approval received. Local Wrangler installed, deployment dry run and local D1 migration passed. Added an entry module exposing only the Cloudflare handler after the native runtime rejected test-helper exports. Native runtime now starts. Two browser OAuth attempts timed out without an authorization code; external activation is blocked on Cloudflare sign-in, not further project permission. No remote resources created; website configuration remains disabled. Reusable CLI wrapper: `sh scripts/cloudflare-counter.sh`.

## December 29, 2026 — Four-digit counter display: COMPLETE

Changed the About counter display to four-digit minimum counts after each two-digit year: `A250000C260000G`. Added script cache versioning and rebuilt the local site. Stored totals, backend counting, rollover and About-only placement remain unchanged. Counts above 9999 expand without truncation.

## December 29, 2026 — Counter relocated beneath social icons

Moved the About-only visitor counter from the copyright row to the former social-links notice position. Removed “Social links to be confirmed.” from the common footer. Four-digit count format, counting behavior and small white text are preserved; no backend changes required.

## December 30, 2026 — Social links added

Connected Instagram, Facebook and X footer icons to the exact owner-provided URLs through site.json. Shared footer order and design preserved; other unconfirmed social destinations remain unchanged.

## December 30, 2026 — Bluesky link added

Connected the shared footer Bluesky icon to the exact owner-provided profile URL, preserving its supplied handle spelling and the existing design.

## December 30, 2026 — Bluesky address corrected

Replaced the footer Bluesky destination with https://bsky.app/profile/iotainsights.bsky.social as requested.

## December 30, 2026 — Sohanur Rahman portrait replaced

Updated the shared researcher photo to the latest owner-supplied portrait on both People and the individual profile. Preserved earlier assets and the new original; versioned filename avoids stale cached images.

## December 30, 2026 — Leadership: Monishankar Sarkar

Added Monishankar Sarkar as Director, Iota Insights, with the exact owner-supplied biography and a linked individual profile. No portrait was provided or found: explicitly marked photo_pending and omitted the image/empty sidebar. Existing team entries and their order are preserved. Portrait remains outstanding.

## December 30, 2026 — Leadership portrait added

Added the owner-supplied Monishankar Sarkar portrait to the Leadership card and individual profile. Cleared the pending-photo flag, retained the original attachment, and preserved the biography and existing team entries.

## December 30, 2026 — Director academic profile capsules

Added ORCID, Google Scholar, Scopus and Web of Science beneath Monishankar Sarkar’s biography using the supplied URLs. Retained the existing ORCID logo treatment and matching compact green capsule styling, with responsive wrapping.

## December 30, 2026 — Academic capsule logos

Added the supplied Google Scholar icon before its blue label and replaced the Scopus label with the supplied orange wordmark. Existing capsule borders, ORCID and destination links remain unchanged.

## December 30, 2026 — Web of Science capsule logo

Added the owner-supplied icon and wordmark inside the existing Web of Science capsule on Monishankar Sarkar’s profile, preserving its URL and shared capsule design.

## December 30, 2026 — Scopus wordmark replaced

Replaced the Scopus capsule image with the latest owner-supplied wordmark using a versioned filename. Preserved capsule styling and destination.

## December 30, 2026 — Web of Science corner cleanup

Replaced the screenshot-derived wordmark with a cleaned image without the dark bottom-right corner. Preserved the capsule, icon and destination; original supplied asset remains archived.

## December 30, 2026 — Subrata Paul leadership profile

Added Subrata Paul as Data Science Advisor, Iota Insights after Monishankar Sarkar in Leadership. Included the supplied portrait and biography once (duplicate paragraph omitted). The supplied URL is Google Scholar and is rendered as a matching Scholar capsule; no ORCID was supplied or invented.

## December 30, 2026 — Subrata Paul biography revised

Replaced the profile biography with the owner’s revised wording, including the NIH position, Applied Mathematics PhD concentration and Ball State University master’s degree. Portrait, designation and Scholar link preserved.

## December 30, 2026 — Subrata Paul ORCID added

Added the owner-supplied ORCID 0000-0002-4482-3338 as a capsule beneath Subrata Paul’s biography, retaining his Google Scholar link.

## December 31, 2026 — Joydeb Garai leadership profile

Added Joydeb Garai as Co-Director, Iota Insights after Subrata Paul in Leadership, with the supplied biography, ORCID and Google Scholar search link. Decoded the supplied HTML ampersands in the Scholar URL. Photo remains pending; no placeholder portrait or unsupplied information added.

## December 31, 2026 — Joydeb Garai portrait added

Added the supplied portrait to Joydeb Garai’s Leadership card and individual profile, cleared the pending-photo flag and preserved his biography and academic links.

## December 31, 2026 — Leadership card sizing

Reduced Leadership cards to a maximum width of 18rem while retaining larger desktop portraits than the Research Team. Removed leadership name underlines, reduced body padding and tightened name/designation spacing. Research Team and individual profile styles remain unchanged.

## December 31, 2026 — Joydeb Garai biography revised

Replaced Joydeb Garai’s biography with the exact revised owner-supplied text. Portrait, designation and academic links preserved.

## December 31, 2026 — Fourth Leadership profile

Added Fahmida Akter Oni, Executive Director, Iota Insights as the fourth Leadership member. Included the supplied portrait, exact biography, ORCID and Google Scholar capsules, preserving existing card sizing and team order.


### December 31, 2026 — Leadership row sizing
Reduced Leadership cards to a maximum of 17rem and arranged four equal columns on desktop, two on tablet and one on mobile. Preserved portraits, profile links, name styling and Research Team layout.


### December 31, 2026 — Smaller Leadership portraits
Reduced Leadership card and portrait width from 17rem to 15.5rem, retaining four desktop columns and responsive wrapping.


### December 31, 2026 — Fahmida Akter Oni designation
Updated Fahmida Akter Oni’s designation and biography to Co-Director across the Leadership listing and individual profile.


### December 31, 2026 — LinkedIn social link
Connected the shared footer LinkedIn logo to https://www.linkedin.com/company/iota-insights/ on all website pages.

## December 31, 2026 — Final pre-deployment audit

- Audited all 21 routes, 11 profiles and 18 unique publications; 26 unit tests, 210 responsive/path checks and 84 axe scans pass after fixes.
- Corrected category publication anchors, enlarged-text profile overflow and nested profile landmarks; hid unconfigured YouTube.
- Archived obsolete images and unpublished records locally; removed unnecessary public assets and nonvisual image metadata. Expanded private-file/credential/export exclusions and checked public output.
- Verified real PDF responses, live read-only visitor-counter integration, isolated session/rollover tests and native local persistence.
- Updated current maintenance/testing documentation. Recorded DNS/mail gaps, restricted external-link checks and large portrait recommendations in TESTING_REPORT.md.
- Created a pre-cleanup local backup; final source backup and local Git checkpoint/bundle capture the audited state. No GitHub upload, website deployment, DNS change or Step 16 execution.


## December 31, 2026 — Complete local audit follow-up
Optimized eleven supplied portraits into profile JPEGs and smaller People-card thumbnails, retaining originals in an excluded archive. Combined profile transfer size reduced by about 84%; previously slow profile mobile LCP improved from 40.8 s to 1.9 s. Added optional validated `photo_card` assets with fallback, preserved layouts/content, updated maintenance documentation and local verification evidence. Restricted external destinations still challenge automated access; deployment and mail setup need destination/provider details. No external settings changed.


## December 31, 2026 — Step 16 preparation
Prepared the `Monishankar365/iota-insights` remote, pinned GitHub Actions workflow with a manual publication gate, `/iota-insights` build, and public-artifact validator. All 27 unit tests and the 21-page artifact check pass. Official GitHub CLI installed locally with release checksum verification; authentication state excluded from Git. Staged (not deployed) the GitHub Pages origin addition for the existing counter backend. Added DEPLOYMENT.md and updated project authorization status. Public upload, repository visibility change, Pages activation and live verification await the owner's approval and authenticated access. No custom-domain or Step 17 changes.

GitHub authentication completed as `Monishankar365`; `Monishankar365/iota-insights` was created and verified as an empty private repository. Local origin is connected. No source uploaded and no Pages publication. Awaiting explicit public-upload/publication approval; Step 16 remains IN PROGRESS.

Owner explicitly approved public upload/publication and the counter-origin update. The existing Worker was updated to allow `https://monishankar365.github.io` (version `728be308-f93f-431a-97ed-4a853e483c80`) without database or DNS changes. GitHub workflow permission is being authorized before source upload.

Following owner approval, the repository was made public and GitHub Actions configured with read-only token defaults, GitHub-owned actions and main-only Pages environment deployment. The counter origin update passed live GET/CORS and OPTIONS checks without adding visits. Source push and Pages launch are waiting on GitHub workflow-scope authorization; no custom-domain change.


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



## Step 18: IN PROGRESS — January 1, 2027

Added generated canonical URLs, sitemap/robots, social-sharing metadata and truthful JSON-LD from existing content. All 30 unit tests pass; public artifact validation passes. Design/body content preserved. Google Search Console verification and sitemap submission await the owner account; see SEO.md. Email configuration and Step 19 are excluded.


## Step 18 verification — January 1, 2027

Website SEO implementation is deployed and verified at https://iotainsights.org/ (run 53123557507, commit fa4a27d). Public sitemap.xml lists all 21 canonical HTTPS routes; robots.txt references it. All 21 canonical/social/JSON-LD metadata checks pass. All 21 visible HTML body sections were compared with the preceding deployment and remained identical. All 30 unit tests, artifact validation, 42 live mobile/desktop route checks and 42 axe scans pass, as do publication search, keyboard navigation, image decoding and read-only counter integration.

External destination checks: 39 URLs, 26 successful HTTP 200 responses, 13 HTTP 403 restrictions (11 ORCID, Scopus and one Wiley chapter). Supplied social URLs returned 200. Restrictions are not evidence of dead links and remain manual-review items; no guessed replacements. Metadata validation parses JSON-LD and checks expected entities/URLs; no claim of Google Rich Results certification or guaranteed rankings/indexing.

Final uncached Chrome mobile lab samples at 375px, 150ms latency and 200KB/s download (no CPU throttling): Home LCP 1.556s/CLS 0; Publications LCP 2.524s/CLS 0.065; Subrata Paul profile LCP 1.780s/CLS 0. These are sampled lab measurements, not field Core Web Vitals. No design/content changes were made to chase scores.

Step 18 remains IN PROGRESS solely for owner-operated Search Console DNS verification and sitemap submission confirmation, plus manual review of access-restricted academic links. Detailed steps: SEO.md. Email configuration is excluded; Step 19 has not started.


## January 1, 2027 — Independent aggregate counter display

With explicit owner approval, About retrieves live aggregate totals independently of visit recording. DNT/GPC prevent session storage and POST /visit, but allow public GET /counts on About. Blocked storage or recording failures do not suppress that read-only display. Format, social-icon position, 30-second refresh, year rollover and session deduplication are preserved. Other opted-out pages make no counter requests. Backend unavailable: hide rather than invent totals. Privacy disclosure clarified; no backend/database changes.

Local isolated SQLite/browser regression tests, 30 unit tests, artifact validation and focused DNT/GPC/storage/recording-failure tests passed. Live verification follows deployment; synthetic production writes are blocked in all tests.


Published-counter verification COMPLETE: deployment run 53160003448 succeeded (website commit 1fedcf0). Fresh live Chrome sessions passed DNT/GPC (zero storage access and zero visit requests), unavailable storage, failed recording, encoded display and About-only placement. All production POST requests were intercepted; no synthetic visits were added. Existing totals are fetched directly from the live aggregate endpoint.
