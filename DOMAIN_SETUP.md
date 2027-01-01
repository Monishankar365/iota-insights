# Custom-domain setup

## Step 17: COMPLETE — January 1, 2027

Canonical live website: https://iotainsights.org/.

Domain ownership is verified by GitHub and the retained DNS TXT challenge. Apex A records and www CNAME propagated to public resolvers. GitHub's documented remove/re-add procedure restarted stalled certificate provisioning; the resulting certificate is approved for both iotainsights.org and www.iotainsights.org (reported expiry April 1, 2027). Normal TLS validation passed on both names before HTTPS enforcement was enabled. GitHub now reports https_enforced=true.

Verification passed: 12 HTTP/HTTPS apex/www destination and path-preserving redirect checks; all 75 deployed files match the validated build over HTTPS; 21 routes at 375px and 1440px (42 checks); 42 axe scans with zero violations; images, publication search/reset and mobile keyboard navigation; no JavaScript errors or page overflow; 27 unit tests and artifact validation. Counter CORS/preflight and About-only display passed using live read-only totals, with production visit writes intercepted. The displayed year pair is 2026/2027; no historical counts were fabricated. Chrome coverage and automated accessibility limits still apply.

The successful root-domain deployment is run 53083217295, website commit 8d71098. No site-content changes were required for certificate recovery. DNS edits were performed by the owner; this agent changed no DNS/email records. Keep the ownership TXT record and GitHub Pages DNS records. GitHub manages certificate renewal. Email delivery and external academic links that block automated access remain separate follow-up items from the earlier audit.

Documentation and local Git backup updated. Step 18 has not started and requires owner approval.

## Historical setup and verification log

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
