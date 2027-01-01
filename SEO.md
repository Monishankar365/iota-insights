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
