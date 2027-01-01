## Step 17: COMPLETE — January 1, 2027

Canonical live website: https://iotainsights.org/.

Domain ownership is verified by GitHub and the retained DNS TXT challenge. Apex A records and www CNAME propagated to public resolvers. GitHub's documented remove/re-add procedure restarted stalled certificate provisioning; the resulting certificate is approved for both iotainsights.org and www.iotainsights.org (reported expiry April 1, 2027). Normal TLS validation passed on both names before HTTPS enforcement was enabled. GitHub now reports https_enforced=true.

Verification passed: 12 HTTP/HTTPS apex/www destination and path-preserving redirect checks; all 75 deployed files match the validated build over HTTPS; 21 routes at 375px and 1440px (42 checks); 42 axe scans with zero violations; images, publication search/reset and mobile keyboard navigation; no JavaScript errors or page overflow; 27 unit tests and artifact validation. Counter CORS/preflight and About-only display passed using live read-only totals, with production visit writes intercepted. The displayed year pair is 2026/2027; no historical counts were fabricated. Chrome coverage and automated accessibility limits still apply.

The successful root-domain deployment is run 53083217295, website commit 8d71098. No site-content changes were required for certificate recovery. DNS edits were performed by the owner; this agent changed no DNS/email records. Keep the ownership TXT record and GitHub Pages DNS records. GitHub manages certificate renewal. Email delivery and external academic links that block automated access remain separate follow-up items from the earlier audit.

Documentation and local Git backup updated. Step 18 has not started and requires owner approval.

## Step 16 deployment history

# Step 16 — GitHub Pages launch plan

Status: **COMPLETE — approved public upload, deployment and live verification succeeded.**

- Owner/account: `Monishankar365`.
- Repository: `https://github.com/Monishankar365/iota-insights`.
- Intended live URL: `https://monishankar365.github.io/iota-insights/` (**deployed and verified**).
- Custom domain: unchanged; do not connect `iotainsights.org` during Step 16.
- Step 17: preparation authorized; external changes require approval. See DOMAIN_SETUP.md.

## Prepared locally

`.github/workflows/pages.yml` uses immutable commit pins for official GitHub Actions. Pushes and pull requests run tests and a `/iota-insights` build. They do **not** publish the website. An owner-approved manual workflow dispatch with `publish: true` uploads only `_site/` and deploys through the `github-pages` environment. The default input is false. Build permissions are read-only; only the gated deployment job gets Pages/OIDC write permissions. No custom domain, personal API token or Cloudflare credential is placed in the workflow.

`scripts/verify_pages_artifact.py` rejects unexpected files, secrets matching common patterns, symlinks, test content, missing internal files/anchors and wrong hosting prefixes. Only the verified static output is uploaded as the Pages artifact. `.nojekyll` is included; `CNAME` is deliberately rejected for this phase.

GitHub authentication succeeded as `Monishankar365`. The repository was created privately and then made public after explicit owner approval at `https://github.com/Monishankar365/iota-insights`; the local Git remote points to it. Actions is enabled with read-only token defaults and the Pages environment is restricted to main. Source is uploaded, workflow authorization is complete, and the approved Pages deployment succeeded.

## Authentication and repository preparation

The official GitHub CLI is installed locally under ignored `.local-tools/`; its downloaded release checksum was verified. Browser/device login is used. Never paste account passwords, personal access tokens or recovery codes into project files or chat. The supplied account email is not inserted into public website contact details or workflow configuration.

After successful login, verify the active account is `Monishankar365`. Check whether the named repository exists and inspect it before changing anything. If absent, create an **empty private** repository, without uploading source or enabling Pages. Private creation prepares the target without exposing the website. GitHub Free Pages requires a public repository, so changing visibility must wait for the owner's public-upload approval.

## Reviewable approval scope

The owner explicitly approved the following launch scope (now executed):

1. Make `Monishankar365/iota-insights` public and push the audited source/checkpoint.
2. Enable GitHub Pages using the Actions source and restrict the `github-pages` environment to the `main` branch.
3. Apply the prepared counter allowlist addition for `https://monishankar365.github.io` to the existing Worker. This leaves the database and recorded totals intact and makes no DNS/custom-domain changes.
4. Run the manual publish workflow and verify the deployed website.

Source intended for upload includes approved site content/assets, templates, build/test scripts, frozen public datasets, project documentation, and backend source/configuration. It excludes authentication state, credentials, API tokens, local originals/archives/backups, virtual environments, dependencies, database exports, browser reports and generated previews. Public account/database IDs and the Worker endpoint are configuration identifiers, not secrets. Existing local commit history has also been reviewed for excluded paths and credential patterns.

## Future deployment procedure

Use the local CLI with `GH_CONFIG_DIR="$PWD/.local-tools/gh-config"` in this workspace. Check account and repository state first. Do not overwrite an existing repository or force-push. Configure the Pages source as `workflow`; do not set a custom domain. Push `main`, then manually dispatch the `Build and publish Iota Insights` workflow with `publish=true` after all required settings and counter origin are ready.

The owner-approved origin addition in `backend/visitor-counter/wrangler.jsonc` is now active in Worker version `728be308-f93f-431a-97ed-4a853e483c80`. Deployment of the website must not run any database migration, reset or synthetic visit seeding.

## Verification required before marking COMPLETE

- Successful Actions build and Pages deployment with reported live URL.
- All 21 public routes and supplied images load at `/iota-insights/`; navigation, anchors, publication search, PDFs and academic links work within third-party availability limits.
- Mobile/desktop and keyboard checks on the deployed origin; no browser errors or broken internal targets.
- GitHub Pages HTTPS; no unexpected redirect to the custom domain.
- About-only counter rendering, valid live CORS/preflight for the GitHub Pages origin, and no fabricated production visits from automated testing. Production session writes remain covered by isolated backend/browser tests; live verification should use read-only requests or opt-outs.
- Privacy/contact content remains accurate. Mail delivery is still unverified (no MX response in preflight); changing email/DNS services is outside this phase.
- Record actual results in README.md, PROJECT_PLAN.md, CHANGELOG.md and TESTING_REPORT.md. Only then mark Step 16 COMPLETE.

Official reference: [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).


## Step 16: COMPLETE — December 31, 2026

Published with explicit owner approval at https://monishankar365.github.io/iota-insights/.
Repository: https://github.com/Monishankar365/iota-insights.
Successful deployment: https://github.com/Monishankar365/iota-insights/actions/runs/53080988165
(deployed website commit `86f9c40c565c4969aa23d3022e5a7d4cc84e0744`).

Verified 21 live routes at mobile and desktop widths (42 checks), image decoding, navigation, publication search, no horizontal overflow or JavaScript errors, and 42 axe scans with zero reported violations. All 27 unit tests and the project-path artifact validation passed. Live counter GET/CORS and POST preflight passed; About-only display was verified using live totals with the browser visit request intercepted, so testing added no production visits. Session writes, deduplication and annual rollover were tested separately with isolated data.

GitHub Pages uses HTTPS and the manually gated Actions workflow; only `_site/` is deployed. The reviewed source excludes credentials, confidential local archives, backups and tool/database state. The Cloudflare origin update is active without resetting historical records. No custom domain or DNS changes were made; Step 17 has not started.

Remaining independent items: configure/verify contact email delivery (no MX found during the audit), manually confirm external ORCID/Scopus/publisher links that block automated access, and supply missing research-project content when available. These do not block the verified GitHub Pages launch. Browser coverage is Chrome; automated accessibility results do not replace manual assistive-technology review.


### Approved Step 17 execution
Owner approved domain, DNS and deployment changes. GitHub Pages now has custom domain `iotainsights.org`. The root-path build passed 27 tests and artifact verification (21 pages, 75 files). HTTPS certificate is not yet issued; DNS still needs owner changes at Porkbun. Account-level ownership verification requires the TXT challenge from https://github.com/settings/pages (Add a domain). Keep that TXT record permanently. No unrelated DNS records were edited; no provider access is connected. Step 17 remains IN PROGRESS pending DNS, ownership verification, certificate and live checks; Step 18 is not started.
