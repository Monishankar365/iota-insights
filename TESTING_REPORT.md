# Pre-deployment audit — December 31, 2026

Website remains local. Step 16 is **NOT STARTED / awaiting approval**. This report supersedes earlier stage-specific results.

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
