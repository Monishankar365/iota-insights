# Custom-domain setup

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
