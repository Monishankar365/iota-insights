# Iota Insights aggregate session counter

**Activated December 29, 2026.** The owner approved backend activation; the website itself remains unpublished.

- Endpoint: `https://iota-visitor-counter.iota-visitor-counter.workers.dev`
- Worker: `iota-visitor-counter`, entry module `entry.js` (only exports Cloudflare handlers).
- Private D1 database: `iota-visitor-counter`, ID `0248c055-e1fb-45f2-96ac-02b85ff6a60a`.
- Initial activation metadata records the actual server time. No historical totals or test visits were inserted into production.
- Cloudflare account authorization is stored encrypted by Wrangler with its key in macOS Keychain, not in this repository.
- Wrangler 4.177.0 is pinned in package.json/package-lock.json. The website remains static and compatible with GitHub Pages.

## Display and counting

The code is `A` + previous two-digit year + four-digit recorded total + `C` + current two-digit year + four-digit recorded total + `G`. Four-digit counts follow the December 29 revision, for example `A250000C260000G`. Totals greater than 9999 expand instead of wrapping or losing recorded visits. The code is rendered exclusively beneath the social icons on About, replacing the former social-links placeholder and retaining copyright-sized typography. No label is displayed. If the service is unavailable the code hides rather than presenting fake totals.

Zero for a pre-activation year means no recorded sessions, not known zero historical visitors. Past traffic cannot be reconstructed. Privacy policy discloses this distinction. Existing records are never reset at New Year.

**Local preview is read-only:** `http://127.0.0.1:8000` and `http://localhost:8000` may read `/counts`, but the backend rejects `/visit` from these origins. The preview script makes no session token and does not count test browsing. About displays real production totals, even before the website is published. Other local pages make no counter requests.

Once the static website is published separately to `https://iotainsights.org` or `https://www.iotainsights.org`, every page participates in session tracking. If a different GitHub Pages origin is selected later, add its exact HTTPS origin to `ALLOWED_ORIGINS` before launch. GitHub project paths are not part of the origin. Do not add local preview origins to the production write allowlist.

## Sessions, history and privacy

A first-party localStorage token uses 256 random bits and is shared across same-origin tabs. It rotates after 30 minutes of recorded inactivity. Navigation, refreshes, return to a visible tab and throttled click/key/scroll activity reuse an active token. Web Locks prevent simultaneous tabs creating separate initial tokens; older browsers without that API have a small initial-tab race. Closed/reopened browser windows within the inactivity interval may remain the same session. These are sessions, not unique people: private windows, other devices, cleared storage, blocking and outages affect totals.

A SHA-256 hash of the token, start year and expiry are stored temporarily. Daily cleanup at 06:17 UTC removes expired session rows. The browser overwrites an expired token on its next tracked interaction; visitors may clear browser storage manually. D1 stores no raw tokens, IPs, paths, referrers, user agents or browsing histories. Annual aggregates and activation metadata are retained indefinitely. Operational backups and maintaining the Cloudflare account are necessary to protect against administrative deletion or loss.

Cloudflare receives network information to deliver the service. The Worker uses IP addresses transiently in the edge rate limiter (60 requests/minute per address/location), and user agents for recognizable-bot filtering. Verified-bot signals and low scores are used when available; score 0 means uncomputed and is not treated as evidence of a bot. No paid Bot Management service was enabled. Public endpoints cannot perfectly authenticate humans, and origins can be spoofed outside a browser. Session metrics are approximate, not security-grade person identification.

DNT/GPC opt-outs skip the tracking script, and blocked storage skips counting. Requests omit cookies/credentials/referrers. Application observability and Worker preview URLs are disabled. Cloudflare's own operational processing remains subject to its policies. No frontend API secrets, registration form or advertising trackers are used.

## Calendar rollover

The Worker uses `America/Chicago` server-side calendar boundaries. No client count/year is trusted. A continuing session across Jan 1 remains attributed to its starting year. An insert trigger increments aggregates only on new session rows inside a transactional D1 batch. Expiring session rows and permanent yearly aggregates are separate tables.

The About display reads totals every 30 seconds while visible, on page return, and at the server-reported next year boundary. Network delay/browser suspension can delay display refresh; the backend year selection is immediate on each request. No annual migration, manual reset or rollover cron is required. About copyright follows the counter's year when a valid response arrives.

## Configuration and maintenance

From the website root, use the installed runtime/tool wrapper:
```sh
sh scripts/cloudflare-counter.sh whoami
sh scripts/cloudflare-counter.sh deploy --dry-run
```

- `src/data/visitor_counter.json`: enabled flag, endpoint, read-only local-preview flag. Do not put credentials here.
- `wrangler.jsonc`: account, D1 binding, write origins, read-only preview origins, timezone, rate limiter and cleanup cron. `ENABLED=true` and `workers_dev=true` are now active.
- `migrations/0001_counter.sql`: tables/index/trigger. Do not rerun a destructive schema setup or recreate the live database.
- The public API has no administration/reset endpoint. Restrict Cloudflare account/API permissions to what is needed.
- `sh scripts/cloudflare-counter.sh deploy` deploys only the counter Worker. Website publication is separate and remains unauthorized.
- Rebuild static pages with `.venv/bin/python scripts/build.py` after content/configuration changes.
- Disable the frontend with `enabled:false`; disable counting with Worker `ENABLED:false` and a backend deployment. Preserve the database.
- Check daily cleanup success. Failed cleanup leaves expired hashes until a successful run; counts are unaffected.
- Export protected backups after approval as appropriate:
  `sh scripts/cloudflare-counter.sh d1 export iota-visitor-counter --remote --output /secure/path/counter.sql`
  Full exports contain temporary session hashes; protect and expire those backup copies. Long-term archives should retain only annual_counts and counter_metadata. Do not commit exports or credentials.
- Do not seed or adjust historical totals to make the display look populated. Never send synthetic `/visit` requests to production.

If authorization expires, run the following and complete sign-in/Allow in the browser:
```sh
sh scripts/cloudflare-counter.sh login --scopes account:read user:read workers_scripts:write workers:write d1:write --use-keyring
```

## Tests and verification

From the website root:
```sh
.venv/lib/python3.9/site-packages/playwright/driver/node tests/visitor_counter_worker.mjs
.venv/bin/python tests/visitor_counter_runtime.py
.venv/bin/python tests/visitor_counter_browser.py
.venv/bin/python tests/visitor_counter_live_browser.py
```

The native runtime test creates only temporary local D1 data and checks persistence after restart. Its test entry overrides Wrangler's synthetic edge bot score; production bot controls are unchanged. The browser regression suite intercepts its test endpoint and uses isolated SQLite. The live browser test uses only the read-only localhost origin and never sends a production `/visit`. The local preview server must be running on port 8000 for browser checks. If the workspace's Playwright driver stalls loading, an identical existing copy under `/tmp/iota-playwright-package` was used during verification; this did not change browser tests or site behavior.

Passed: annual rollover and retained history; atomic duplicate/parallel requests; inactivity; input/origin/rate/bot protections; native migration and persistence; real deployed HTTPS/CORS and rejected writes from preview; About-only visible code, no preview storage, matching typography, mobile reflow, refresh and no page errors. Production count rows remained empty after verification.

Official references: [D1 transactions](https://developers.cloudflare.com/d1/worker-api/d1-database/), [Wrangler D1 commands](https://developers.cloudflare.com/workers/wrangler/commands/d1/), [Rate limits](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/), [Bot-score definitions](https://developers.cloudflare.com/bots/concepts/bot-score/). Rate limiting is approximate per edge location, not a strict global quota.

## Step 16 origin preparation — December 31, 2026

Following explicit owner approval, `https://monishankar365.github.io` was added to the live production allowlist for the `iota-insights` Pages site. Worker version `728be308-f93f-431a-97ed-4a853e483c80` is deployed. Do not reset or migrate the D1 database for this change. Custom-domain configuration is outside Step 16.


The Step 16 website is now live at https://monishankar365.github.io/iota-insights/ Live GET/CORS, POST preflight and About-only display verification passed. Automated live verification created no production visits; write/deduplication/rollover tests use isolated data. No further external configuration is required for tracking on this GitHub Pages origin.


## Custom-domain verification — January 1, 2027

Step 17 is complete at https://iotainsights.org/. Existing domain origin allowlists required no change. Live CORS/preflight, About-only display and 2026/2027 year selection passed with no synthetic production visits. Historical records remain unchanged.


## January 1, 2027 — Independent aggregate counter display

With explicit owner approval, About retrieves live aggregate totals independently of visit recording. DNT/GPC prevent session storage and POST /visit, but allow public GET /counts on About. Blocked storage or recording failures do not suppress that read-only display. Format, social-icon position, 30-second refresh, year rollover and session deduplication are preserved. Other opted-out pages make no counter requests. Backend unavailable: hide rather than invent totals. Privacy disclosure clarified; no backend/database changes.

Local isolated SQLite/browser regression tests, 30 unit tests, artifact validation and focused DNT/GPC/storage/recording-failure tests passed. Live verification follows deployment; synthetic production writes are blocked in all tests.


Published-counter verification COMPLETE: deployment run 53160003448 succeeded (website commit 1fedcf0). Fresh live Chrome sessions passed DNT/GPC (zero storage access and zero visit requests), unavailable storage, failed recording, encoded display and About-only placement. All production POST requests were intercepted; no synthetic visits were added. Existing totals are fetched directly from the live aggregate endpoint.
