## Step 18: COMPLETE — January 1, 2027

Live site: https://iotainsights.org/. Owner confirmed successful Google Search Console domain ownership verification, sitemap submission and discovery of all 21 pages. This account-side result is owner-confirmed; the agent independently verified the public sitemap, robots and metadata. Discovery is not a guarantee that every page is indexed or ranked.

Final verification: 30 unit tests; artifact validation; 42 live page checks across 375px/1440px; 42 axe scans with zero violations; publication search/reset, mobile keyboard navigation, image loading and About-only counter display. All 77 deployed public files exactly match the tested build over HTTPS. Canonicals, social metadata and safely serialized JSON-LD are valid on all 21 pages. Visible HTML bodies were preserved by the SEO change.

Security checks: GitHub ownership remains verified, HTTPS enforced, and HTTP/www redirects preserve page paths. Scanned 150 tracked files for excluded private paths and common credential patterns with no findings; no insecure HTTP references were found in rendered markup. The isolated Worker/SQLite suite passed parallel deduplication, inactivity, two annual rollovers, history retention, bot/origin/input/rate controls. Production test visits were blocked. These checks are scoped verification, not a penetration test or guarantee against every vulnerability.

Final uncached mobile Chrome lab samples (375px, 150ms latency, 200KB/s download, no CPU slowdown): Home LCP 1.556s / CLS 0; Publications LCP 2.572s / CLS 0.065; Subrata Paul profile LCP 1.800s / CLS 0. Results are lab samples rather than field Core Web Vitals; the Publications sample is slightly above the 2.5-second LCP target. No redesign or content alteration was made.

The prior complete external-link check returned 26 HTTP 200 responses, including supplied social links. Thirteen destinations (11 ORCID, Scopus, one Wiley chapter) restrict automated access; they remain unmodified and cannot be certified by this audit. This is a documented third-party verification limitation, with no confirmed missing internal file or broken internal link.

Final source archive, Git bundle and SHA-256 checksums are saved locally under .local-backups/step18-final-2027-01-01*. Backups and test reports remain excluded from public Git. Email configuration is excluded. Step 19 has not started and requires owner approval.

## Historical implementation and test log

## Step 17: COMPLETE — January 1, 2027

Canonical live website: https://iotainsights.org/.

Domain ownership is verified by GitHub and the retained DNS TXT challenge. Apex A records and www CNAME propagated to public resolvers. GitHub's documented remove/re-add procedure restarted stalled certificate provisioning; the resulting certificate is approved for both iotainsights.org and www.iotainsights.org (reported expiry April 1, 2027). Normal TLS validation passed on both names before HTTPS enforcement was enabled. GitHub now reports https_enforced=true.

Verification passed: 12 HTTP/HTTPS apex/www destination and path-preserving redirect checks; all 75 deployed files match the validated build over HTTPS; 21 routes at 375px and 1440px (42 checks); 42 axe scans with zero violations; images, publication search/reset and mobile keyboard navigation; no JavaScript errors or page overflow; 27 unit tests and artifact validation. Counter CORS/preflight and About-only display passed using live read-only totals, with production visit writes intercepted. The displayed year pair is 2026/2027; no historical counts were fabricated. Chrome coverage and automated accessibility limits still apply.

The successful root-domain deployment is run 53083217295, website commit 8d71098. No site-content changes were required for certificate recovery. DNS edits were performed by the owner; this agent changed no DNS/email records. Keep the ownership TXT record and GitHub Pages DNS records. GitHub manages certificate renewal. Email delivery and external academic links that block automated access remain separate follow-up items from the earlier audit.

Documentation and local Git backup updated. Step 18 has not started and requires owner approval.

## Earlier audit history

## Step 16: COMPLETE — December 31, 2026

Published with explicit owner approval at https://monishankar365.github.io/iota-insights/.
Repository: https://github.com/Monishankar365/iota-insights.
Successful deployment: https://github.com/Monishankar365/iota-insights/actions/runs/53080988165
(deployed website commit `86f9c40c565c4969aa23d3022e5a7d4cc84e0744`).

Verified 21 live routes at mobile and desktop widths (42 checks), image decoding, navigation, publication search, no horizontal overflow or JavaScript errors, and 42 axe scans with zero reported violations. All 27 unit tests and the project-path artifact validation passed. Live counter GET/CORS and POST preflight passed; About-only display was verified using live totals with the browser visit request intercepted, so testing added no production visits. Session writes, deduplication and annual rollover were tested separately with isolated data.

GitHub Pages uses HTTPS and the manually gated Actions workflow; only `_site/` is deployed. The reviewed source excludes credentials, confidential local archives, backups and tool/database state. The Cloudflare origin update is active without resetting historical records. No custom domain or DNS changes were made; Step 17 has not started.

Remaining independent items: configure/verify contact email delivery (no MX found during the audit), manually confirm external ORCID/Scopus/publisher links that block automated access, and supply missing research-project content when available. These do not block the verified GitHub Pages launch. Browser coverage is Chrome; automated accessibility results do not replace manual assistive-technology review.


# Pre-deployment audit — December 31, 2026

The following pre-deployment findings are historical. The completed live verification below supersedes their launch-status statements.

## Verified coverage

- 21 public routes: five main pages, four category subpages, privacy, and 11 individual profiles (four Leadership, seven Research Team).
- 18 unique publications; no duplicate IDs, titles or DOI values. Multiple category placements are intentional. Citations remain ordinary APA-style text with italic journal names. User-supplied biographies, roles and affiliations are preserved; this audit does not independently certify academic credentials.
- 26 Python unit tests pass, including frozen data/checksum comparisons, escaping, unsafe URL validation, incomplete-record rejection, draft suppression and profile generation.
- 210 Chrome page checks: all 21 routes × five widths (320, 375, 768, 1024, 1440) × root/project base paths. All internal links/fragments, images, language/main/h1 structure, unique IDs and 200% text reflow pass.
- 84 axe scans (21 routes × two widths × two paths): **zero violations** after fixes. Automated results do not replace screen-reader/manual accessibility review or certify untested browsers.
- Interactive checks pass: category-to-publication anchors on Home/Research/About, five publication sections, search/reset/no-results, all 11 biographies/ORCID links, keyboard mobile navigation, and no-JavaScript publication access.
- Two externally linked PDF resources returned HTTP 200 and valid `%PDF` signatures. No local PDF or CV is published without supplied content. Local poverty CSV/SVG assets exist and decode; chart values match frozen source snapshots.
- Branding in public output uses Iota Insights / iota insights; typography, header/footer and profile capsules remain consistent. Desktop People screenshot reviewed.

## Fixes and cleanup

- Fixed the remaining research-category subpage publication links to use section anchors.
- Fixed academic capsule overflow at enlarged text sizes; profile layout now stacks on tablet widths.
- Replaced nested complementary landmarks in the profile layout with a neutral sidebar container, fixing the shared accessibility finding.
- Hid the unconfigured YouTube icon; all five supplied social links remain active.
- Archived 13 obsolete images, ten unpublished People records (including nine empty slots), and one incomplete publication record in excluded local archives. Reusable layouts remain available; future profiles do not need empty slots.
- Removed the unused original-logo copy and archived inequality/temperature chart assets from website output. Original uploads and frozen data are preserved locally.
- Removed nonvisual image metadata from web copies without re-encoding image pixels; ICC color profiles and APP11 provenance blocks remain intact.
- Updated outdated unit-test expectations to match approved section links and citation presentation. Current acceptance commands are in README.md.

## External links and launch configuration

39 distinct rendered external links were checked: 26 returned HTTP 200, 12 returned HTTP 403, and Scopus returned HTTP 302 that the client could not complete. The 403 group contains the 11 ORCID links and the Wiley chapter DOI `10.1002/9781394235278.ch2`. These are **manual-verification items**, not proven dead links; supplied URLs were not replaced with guesses. Successful HTTP responses also do not prove a page's bibliographic accuracy. Detailed local results: `test-results/external-links.json`.

Read-only DNS checks returned root A records `207.207.210.107` and `207.207.210.229`; `www.iotainsights.org` has CNAME `pixie.porkbun.com.`. No MX record was returned. GitHub Pages/domain/HTTPS setup remains pending, and delivery to `info@`, `collaboration@` and `research@iotainsights.org` must be configured/verified. No DNS or hosting settings were changed and no email was sent.

Four research-category pages still have no supplied project records. The incomplete “Women, Employment and Inequality” entry remains unpublished pending its author list. YouTube remains hidden until its URL is supplied. These are content gaps, not fabricated entries or broken links.

## Visitor counter

- Previously approved Worker/D1 backend responds over HTTPS; live read-only preview CORS works. The website itself is unpublished.
- Only About shows the code beneath social icons. Local preview makes GET `/counts` requests, creates no session identifier and never writes production visits.
- Actual Worker + SQLite tests pass for concurrency/deduplication, 30-minute expiry, 2026→2027→2028 rollover, permanent yearly history, bot filtering, input/origin validation and rate limiting.
- Native local Cloudflare runtime tests pass for migrations and persistence across restart. Browser tests pass for refresh/navigation/shared tabs, failure hiding, placement and responsiveness. Live read-only smoke test passes.
- Production allowlist is `https://iotainsights.org` and `https://www.iotainsights.org`. A different GitHub Pages origin requires an explicit backend configuration update before launch. Quotas, ongoing D1 backups and cleanup monitoring remain operational responsibilities; no remote database export or configuration change was made during this audit.

## Performance and remaining recommendations

Throttled mobile local samples (150 ms latency, 200 KB/s, CPU slowdown in main audit): Home LCP about **1.67 s**, About about **2.99 s**, both CLS **0**. These are lab samples, not production field metrics. Before optimization, some owner-supplied portraits were large: Subrata's PNG is about 7.6 MB and Monishankar's about 2.5 MB. **Resolved in the follow-up:** all eleven portraits now use compact profile JPEGs and separate card thumbnails. Combined profile bytes fell from 12,757,128 to 2,091,490; card thumbnails total 1,005,530 bytes. Subrata’s portrait fell from 7,990,107 to 213,483 bytes (72,347-byte card thumbnail). The same throttled mobile test improved from LCP **40.78 s / 8.10 MB** to **1.87 s / 0.319 MB**, without CPU throttling. Original photos and existing crops are preserved. Results: `test-results/profile-performance-optimized.json` and `portrait-optimization.json`.

## Repository, privacy and backups

Public output contains only HTML, web assets and `.nojekyll`; no source JSON, backend code, credentials, database exports, confidential documents, unpublished records or synthetic fixtures were found. Candidate Git files were scanned for common credential/private-key patterns with no matches; this is a bounded scan, not a guarantee against every secret format. The public endpoint and Cloudflare account/database IDs are non-secret configuration identifiers.

Expanded `.gitignore` excludes originals/design references, local archives/backups, generated sites, environment files, keys, database/export formats, Wrangler state, dependencies and test artifacts. Public biographies/contact information are intentional owner-supplied content.

Before-cleanup backup: `.local-backups/predeployment-before-cleanup-2026-12-31.tar.gz`. A final source backup and Git bundle/checkpoint are created after verification. Backups exclude credentials, dependency folders and live database data. With no pre-existing Git author identity, the local checkpoint uses the explicit automation identity `Codex local checkpoint <codex@localhost>` for this commit only.

No GitHub upload, website publication, DNS change or Step 16 work was performed.


### Follow-up verification
26 unit tests and current interactive browser checks pass after portrait optimization. All 48 focused portrait/page checks (People plus 11 profiles, desktop/mobile, root/project paths) pass with zero axe violations. Updated sources are captured in the follow-up local backup and Git checkpoint. A fresh real-browser attempt still received Cloudflare access challenges from representative ORCID, Scopus and Wiley destinations; no challenge bypass or fabricated verification was attempted. Domain/email setup still requires the deployment destination and provider details. Local corrections do not activate Step 16.

## Step 16 local preparation — December 31, 2026

The exact target project prefix is `/iota-insights`. All 27 unit tests pass, including a new public-artifact boundary/hosting-path test. The generated artifact contains 21 pages and 75 files (9,242,068 bytes). Static checks validate files, internal targets/fragments, allowed extensions, absence of symlinks and common secret/fixture patterns. Workflow YAML parses; manual `publish` defaults false and deployment is gated. Official Actions are pinned to verified release commit IDs. Reachable Git history scan covered 160 blobs with no excluded private paths or common credential patterns found. Local Git remote is configured; authenticated remote creation and public upload/publication remain pending. No live Pages test has yet been performed.

All 42 final desktop/mobile route checks passed at the exact `/iota-insights/` prefix; the root local preview was restored.

GitHub authentication completed as `Monishankar365`; `Monishankar365/iota-insights` was created and verified as an empty private repository. Local origin is connected. No source uploaded and no Pages publication. Awaiting explicit public-upload/publication approval; Step 16 remains IN PROGRESS.

Following owner approval, the repository was made public and GitHub Actions configured with read-only token defaults, GitHub-owned actions and main-only Pages environment deployment. The counter origin update passed live GET/CORS and OPTIONS checks without adding visits. Source push and Pages launch are waiting on GitHub workflow-scope authorization; no custom-domain change.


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



## Step 18 verification — January 1, 2027

Website SEO implementation is deployed and verified at https://iotainsights.org/ (run 53123557507, commit fa4a27d). Public sitemap.xml lists all 21 canonical HTTPS routes; robots.txt references it. All 21 canonical/social/JSON-LD metadata checks pass. All 21 visible HTML body sections were compared with the preceding deployment and remained identical. All 30 unit tests, artifact validation, 42 live mobile/desktop route checks and 42 axe scans pass, as do publication search, keyboard navigation, image decoding and read-only counter integration.

External destination checks: 39 URLs, 26 successful HTTP 200 responses, 13 HTTP 403 restrictions (11 ORCID, Scopus and one Wiley chapter). Supplied social URLs returned 200. Restrictions are not evidence of dead links and remain manual-review items; no guessed replacements. Metadata validation parses JSON-LD and checks expected entities/URLs; no claim of Google Rich Results certification or guaranteed rankings/indexing.

Final uncached Chrome mobile lab samples at 375px, 150ms latency and 200KB/s download (no CPU throttling): Home LCP 1.556s/CLS 0; Publications LCP 2.524s/CLS 0.065; Subrata Paul profile LCP 1.780s/CLS 0. These are sampled lab measurements, not field Core Web Vitals. No design/content changes were made to chase scores.

Step 18 remains IN PROGRESS solely for owner-operated Search Console DNS verification and sitemap submission confirmation, plus manual review of access-restricted academic links. Detailed steps: SEO.md. Email configuration is excluded; Step 19 has not started.
