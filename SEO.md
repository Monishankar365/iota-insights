## Step 18: COMPLETE — January 1, 2027

Live site: https://iotainsights.org/. Owner confirmed successful Google Search Console domain ownership verification, sitemap submission and discovery of all 21 pages. This account-side result is owner-confirmed; the agent independently verified the public sitemap, robots and metadata. Discovery is not a guarantee that every page is indexed or ranked.

Final verification: 30 unit tests; artifact validation; 42 live page checks across 375px/1440px; 42 axe scans with zero violations; publication search/reset, mobile keyboard navigation, image loading and About-only counter display. All 77 deployed public files exactly match the tested build over HTTPS. Canonicals, social metadata and safely serialized JSON-LD are valid on all 21 pages. Visible HTML bodies were preserved by the SEO change.

Security checks: GitHub ownership remains verified, HTTPS enforced, and HTTP/www redirects preserve page paths. Scanned 150 tracked files for excluded private paths and common credential patterns with no findings; no insecure HTTP references were found in rendered markup. The isolated Worker/SQLite suite passed parallel deduplication, inactivity, two annual rollovers, history retention, bot/origin/input/rate controls. Production test visits were blocked. These checks are scoped verification, not a penetration test or guarantee against every vulnerability.

Final uncached mobile Chrome lab samples (375px, 150ms latency, 200KB/s download, no CPU slowdown): Home LCP 1.556s / CLS 0; Publications LCP 2.572s / CLS 0.065; Subrata Paul profile LCP 1.800s / CLS 0. Results are lab samples rather than field Core Web Vitals; the Publications sample is slightly above the 2.5-second LCP target. No redesign or content alteration was made.

The prior complete external-link check returned 26 HTTP 200 responses, including supplied social links. Thirteen destinations (11 ORCID, Scopus, one Wiley chapter) restrict automated access; they remain unmodified and cannot be certified by this audit. This is a documented third-party verification limitation, with no confirmed missing internal file or broken internal link.

Final source archive, Git bundle and SHA-256 checksums are saved locally under .local-backups/step18-final-2027-01-01*. Backups and test reports remain excluded from public Git. Email configuration is excluded. Step 19 has not started and requires owner approval.

## Historical implementation and test log

# Search setup — Step 18

Status: IN PROGRESS. Website SEO implementation is ready; live deployment verification and owner-operated Google Search Console verification/submission are required before completion. Email configuration and Step 19 are excluded.

## Implemented

- Unique page titles and descriptions, preserving visible headings and body content. The homepage has a descriptive search title; other pages retain their existing names with the Iota Insights brand.
- Absolute HTTPS canonicals at https://iotainsights.org, independent of local/project preview paths.
- Open Graph and Twitter summary metadata with existing logo/profile images.
- Safely serialized JSON-LD: Organization, WebSite, WebPage/CollectionPage/AboutPage, and ProfilePage with Person fields drawn only from published records. No invented dates, ratings, degrees or publications. Rich-result eligibility/indexing is not guaranteed.
- Generated sitemap.xml includes all published routes, including genuine profiles, excludes drafts/previews and uses no fabricated last-modified timestamps.
- robots.txt allows crawling and advertises the sitemap. Foundation previews use noindex/nofollow and disallow crawling; preview output must never be deployed.

Edit page descriptions and optional seo_title in src/data/pages.json. Profile metadata derives from people.json; shared implementation is scripts/seo.py. Sitemap and robots are regenerated with every build. Canonical production origin is deliberately fixed in scripts/seo.py. Run the unit tests and artifact validator after changes.

## Google Search Console — owner steps

1. Sign in at https://search.google.com/search-console with the Google account that should own this site.
2. Add property, choose Domain, and enter iotainsights.org without a scheme or path.
3. Copy Google's google-site-verification=… TXT value. In Porkbun DNS, add a NEW TXT record with Host blank and Answer exactly that value; default TTL is fine. Do not replace GitHub's verification TXT, mail records or any existing record. This value is public DNS information, not a password. Do not share credentials.
4. Return to Google and click Verify after DNS propagation. Keep the TXT record permanently.
5. Once the deployed sitemap is available, open Sitemaps and submit https://iotainsights.org/sitemap.xml. Confirm the report accepts it and shows no fetch/parse error.
6. Use URL Inspection for https://iotainsights.org/ and representative research, publications and profile URLs; run Test Live URL and request indexing where available. Search indexing is asynchronous and not guaranteed by submission.
7. Review Page indexing and performance reports after Google has collected data. No Analytics script or new tracking service is installed by this change.

Owner verification and submission must be reported or inspected; do not claim they were completed merely because the sitemap is publicly reachable. GitHub ownership verification does not verify a Google property.

References:
- https://support.google.com/webmasters/answer/9008080
- https://support.google.com/webmasters/answer/7451001
- https://developers.google.com/search/docs/appearance/structured-data/organization
- https://developers.google.com/search/docs/appearance/structured-data/profile-page


## Step 18 verification — January 1, 2027

Website SEO implementation is deployed and verified at https://iotainsights.org/ (run 53123557507, commit fa4a27d). Public sitemap.xml lists all 21 canonical HTTPS routes; robots.txt references it. All 21 canonical/social/JSON-LD metadata checks pass. All 21 visible HTML body sections were compared with the preceding deployment and remained identical. All 30 unit tests, artifact validation, 42 live mobile/desktop route checks and 42 axe scans pass, as do publication search, keyboard navigation, image decoding and read-only counter integration.

External destination checks: 39 URLs, 26 successful HTTP 200 responses, 13 HTTP 403 restrictions (11 ORCID, Scopus and one Wiley chapter). Supplied social URLs returned 200. Restrictions are not evidence of dead links and remain manual-review items; no guessed replacements. Metadata validation parses JSON-LD and checks expected entities/URLs; no claim of Google Rich Results certification or guaranteed rankings/indexing.

Final uncached Chrome mobile lab samples at 375px, 150ms latency and 200KB/s download (no CPU throttling): Home LCP 1.556s/CLS 0; Publications LCP 2.524s/CLS 0.065; Subrata Paul profile LCP 1.780s/CLS 0. These are sampled lab measurements, not field Core Web Vitals. No design/content changes were made to chase scores.

Step 18 remains IN PROGRESS solely for owner-operated Search Console DNS verification and sitemap submission confirmation, plus manual review of access-restricted academic links. Detailed steps: SEO.md. Email configuration is excluded; Step 19 has not started.
