# Step 16 — GitHub Pages launch plan

Status: **IN PROGRESS; owner approved public upload, publication and the counter origin update. GitHub workflow-scope authorization and live Pages verification remain pending.**

- Owner/account: `Monishankar365`.
- Repository: `https://github.com/Monishankar365/iota-insights`.
- Intended live URL: `https://monishankar365.github.io/iota-insights/` (**not yet deployed or verified**).
- Custom domain: unchanged; do not connect `iotainsights.org` during Step 16.
- Step 17: not authorized.

## Prepared locally

`.github/workflows/pages.yml` uses immutable commit pins for official GitHub Actions. Pushes and pull requests run tests and a `/iota-insights` build. They do **not** publish the website. An owner-approved manual workflow dispatch with `publish: true` uploads only `_site/` and deploys through the `github-pages` environment. The default input is false. Build permissions are read-only; only the gated deployment job gets Pages/OIDC write permissions. No custom domain, personal API token or Cloudflare credential is placed in the workflow.

`scripts/verify_pages_artifact.py` rejects unexpected files, secrets matching common patterns, symlinks, test content, missing internal files/anchors and wrong hosting prefixes. Only the verified static output is uploaded as the Pages artifact. `.nojekyll` is included; `CNAME` is deliberately rejected for this phase.

GitHub authentication succeeded as `Monishankar365`. The repository was created privately and then made public after explicit owner approval at `https://github.com/Monishankar365/iota-insights`; the local Git remote points to it. Actions is enabled with read-only token defaults and the Pages environment is restricted to main. No source has been uploaded yet; workflow-scope authorization is pending.

## Authentication and repository preparation

The official GitHub CLI is installed locally under ignored `.local-tools/`; its downloaded release checksum was verified. Browser/device login is used. Never paste account passwords, personal access tokens or recovery codes into project files or chat. The supplied account email is not inserted into public website contact details or workflow configuration.

After successful login, verify the active account is `Monishankar365`. Check whether the named repository exists and inspect it before changing anything. If absent, create an **empty private** repository, without uploading source or enabling Pages. Private creation prepares the target without exposing the website. GitHub Free Pages requires a public repository, so changing visibility must wait for the owner's public-upload approval.

## Reviewable approval scope

Before execution, request approval to:

1. Make `Monishankar365/iota-insights` public and push the audited source/checkpoint.
2. Enable GitHub Pages using the Actions source and restrict the `github-pages` environment to the `main` branch.
3. Apply the prepared counter allowlist addition for `https://monishankar365.github.io` to the existing Worker. This leaves the database and recorded totals intact and makes no DNS/custom-domain changes.
4. Run the manual publish workflow and verify the deployed website.

Source intended for upload includes approved site content/assets, templates, build/test scripts, frozen public datasets, project documentation, and backend source/configuration. It excludes authentication state, credentials, API tokens, local originals/archives/backups, virtual environments, dependencies, database exports, browser reports and generated previews. Public account/database IDs and the Worker endpoint are configuration identifiers, not secrets. Existing local commit history has also been reviewed for excluded paths and credential patterns.

## Commands after approval only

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
