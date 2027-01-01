# Content and layout maintenance

Edit UTF-8 JSON in `src/data/`, never the generated output. Validate with `.venv/bin/python scripts/build.py`; malformed JSON and invalid known constraints fail visibly.

## Site and navigation

`site.json` owns branding, description, logo paths, copyright year, emails, location, confirmation status, social links, and ordered navigation. Null email fields display explicit confirmation text, not invented email links. Social entries use `label` and `url` and should be added only when confirmed. Preserve the provisional-address flag until confirmed.

## Page manifest

Each entry in `pages.json` has `url`, `template`, `title`, `description`, and boolean `published`. General editorial pages can have `paragraphs`, a list of plain-text paragraphs. Research and Publications layouts read their shared data collections. Profile routes are generated automatically from published `people.json` records; do not add profile entries to the manifest.

Routes: `/`, `/research/`, `/research/<category-id>/`, `/publications/`, `/people/`, `/people/<person-id>/`, `/about/`, and `/privacy/`. Home, Privacy, Research, its four category subpages, Publications, People, and the profile system are implemented through Step 14, including standalone About. Published routes activate navigation links; About now links to its standalone page.

## Research categories and research entries

The four stable category IDs are `poverty`, `hunger-food-security`, `climate-sustainability`, and `inequality`. Category fields: `id`, `title`, `description`, `questions`, `image`, `image_alt`, and dedicated-page `url`. The homepage now automatically uses each category's published URL; `home_url` remains a fallback. The Research index uses the text-led category grid from the reference screenshot, without repeating the homepage images.

Research records use `id`, `title`, `categories` (list of category IDs), `status` (`completed`, `ongoing`, `working-paper`, or `in-press`), `description`, `publication_ids`, and boolean `published`. Optional `doi`, `external_url`, and `pdf` links appear only when supplied. Each category page groups published records in the fixed order Completed research, Ongoing research, Working papers, In-press papers. Empty groups are omitted; a single neutral empty-state message appears if the category has no public records.

To add research: create a unique lowercase hyphenated ID, select one or more categories, enter verified title/description and status, and leave `published: false` until ready. Reference existing publication IDs for linked papers. Draft publications are not linked even when referenced. Set `published: true`, rebuild, and verify the relevant category pages. Unknown references or invalid statuses fail validation.

## Publications

Fields supported by the reusable component: `id`, `published`, `categories`, `title`, `authors` (ordered list), `year`, `journal`, `abstract`, optional `volume`, `issue`, `pages`, optional complete `citation`, `doi` (identifier such as `10.…`, not a full URL), `external_url`, and `pdf` (local asset path or HTTPS URL). Omit unavailable optional fields or set them to null. Published records require a real title, at least one author, and at least one category. Year can be null for undated/in-press work; do not guess it.

To add a paper, enter its verified metadata in `publications.json`, initially with `published: false`. Put a permitted downloadable PDF in `src/assets/papers/`, then set `pdf` to `/assets/papers/<filename>.pdf`. The build checks that local PDF files exist, remain within that directory, and have a PDF signature. Verify any external HTTPS URLs and redistribution rights before activating them. No placeholder DOI or PDF should be added. Set `published: true` and rebuild when the record is ready.

Publication cards display author/year/journal details, area tags, optional abstract, citation, and available links. Citation text is composed only from provided fields, including volume/issue/pages when supplied; `citation` overrides it for a verified preferred format. DOI identifiers become encoded `https://doi.org/…` links. Each record has a stable fragment `/publications/#publication-<id>` for research/profile cross-links.

The library renders each record once even when assigned to multiple areas. Filtering by any assigned area includes it. Filters combine research area, year (including undated), and case-insensitive phrase search across visible record text, including authors, abstracts and citations. Sorting supports newest, oldest, and title; undated records sort last for year-based orders. Clear filters resets everything. Query parameters `area`, `year`, `q`, and `sort` retain filter state across refresh and enable shareable filtered URLs. Category-page links preselect their area. Without JavaScript, all public records and native abstract/citation disclosures remain available and filter controls are hidden.

The research array remains empty; the publication array now contains 18 owner-supplied or previously verified publications. Do not copy synthetic test records into them. Introductory and empty-state copy is editable in `catalog.json`.

## People and profiles

Profile/card fields: `id`, `published`, `group` (`leadership` or `team`), `name`, `photo`, `designation`, `affiliation`, `about` (plain-text paragraphs in the researcher's own words), `interests` (list), `google_scholar`, `orcid`, `linkedin`, `website`, `cv`, `selected_publications` (publication IDs), and `additional_sections` (objects containing `title` and `text`).

The People collection contains 11 genuine published profiles. Unused drafts were moved to an excluded local archive during the pre-deployment audit. To add a person, create a record with a stable lowercase hyphenated ID, supplied information, and group `leadership` or `team`. Add further records with the same fields as needed. Array order controls card order within each group. Up to five published leaders and ten published team members are accepted; exceeding capacity fails validation rather than silently dropping anyone.

Published records require a name, designation and photograph (except the documented pending-leadership-photo case). Research interests may be empty when none have been supplied. Keep incomplete records `published: false`; they produce neither cards nor profile HTML. Supply authorized portraits under `src/assets/images/` and set `photo` to `/assets/images/<filename>`, or use a verified HTTPS image URL. Document image permission in ASSET_CREDITS.md. Add first-person biography paragraphs to `about`; never infer personal facts or affiliations.

Optional fields can be omitted or null (list fields should be omitted or `[]`). External academic/social/personal links must be HTTPS. Put a permitted CV in `src/assets/cv/` and set `cv` to `/assets/cv/<filename>.pdf`; the build checks existence, path containment and PDF signature. HTTPS CVs are supported, but external availability and browser download behavior depend on their host. Unavailable links are omitted. Selected publications reference existing IDs in `publications.json`; only published papers appear and empty headings are suppressed. Extra sections use plain-text `title` and `text` pairs.

Once a complete, verified record is set to `published: true`, rebuild. The card's photograph and name automatically link to `/people/<id>/`; no duplicated templates or route declarations are needed. Setting it back to false and rebuilding removes the old profile output. Keep IDs stable after sharing URLs. Inspect portrait crops, biography and optional links before release. Copy in `people_page.json` controls the People introduction and both empty-state messages.

## Reuse and assets

Extend `layouts/page.html` for editorial pages, or `base.html` for a specialized arrangement. Import macros from `components.html` with context. Reuse the shared header/footer includes; do not copy them per page. Always use the `url` filter for local assets and links so project-path hosting works.

Store future assets under `src/assets/`; the supplied root logo is copied automatically. Record source/license information in ASSET_CREDITS.md. Verified chart data and its source/version/units/baseline/citations should be added as separate data files during Step 11. Do not mix illustrative test data with real site collections.

## Homepage editing — Step 11

`home.json` controls the heading, mission, hero asset/alternative text, exactly three `hero_boxes`, and section introductions. Each box has `label`, `title`, `text`, and `url`; set URL to null to render a nonlinked box. All copy is plain text and autoescaped. Mission and category descriptions are editable drafts for the user's review, not claims about completed research.

`charts.json`, chart SVGs, CSVs, and public source notes are generated by `scripts/prepare_charts.py` from `data/sources/`. Do not edit generated numbers manually. Review a new source version before replacing snapshots, rerun preparation, inspect the charts, and run tests. No automatic online refresh occurs.

Footer logo and social placeholders are configured in `site.json`. Social entries have `label`, `icon` (`linkedin`, `x`, or `youtube`), and optional URL. Null URLs are noninteractive labeled placeholders. Confirm actual platforms/accounts before activating them. The provisional address and null contact/collaboration emails remain editable; the privacy page text is in `pages.json` and must be reviewed for actual hosting and services before launch.

## About and contact — Step 14

`src/data/about.json` holds the introduction, mission, vision, objectives, research philosophy, interdisciplinary approach and collaboration copy. This is proposed editorial language based on the requested research scope, ready for owner review; it does not establish a legal status, institutional history, partnerships or affiliations. Categories come from `categories.json` so titles and destinations remain consistent.

`site.json` centrally controls `contact_description`, `collaboration_description`, `contact_email`, `collaboration_email`, social URLs, location and `location_confirmed`. Enter only verified email addresses (without a `mailto:` prefix); null emails render confirmation notices and no email links. Confirmed values become mailto links across every page on rebuild. Social confirmation text disappears when all configured URLs are supplied. Keep the provisional address flag false until confirmed; it does not establish university affiliation. The About contact button points to the shared footer's `#contact` section. No contact form or email delivery service is installed.

## Responsive hero delivery

Step 15 adds optional `home.hero_image_small` (1280px) alongside `home.hero_image` (1920px). The template selects the appropriate file with srcset; this remains one hero image, not multiple panels. If replacing the artwork, supply matching derivatives or remove the optional smaller-image field. Original art remains preserved. Shared logo URLs now reference smaller delivery JPEGs; source PNGs remain available.

## December 13 evidence-section revision

The homepage now selects only the poverty series from `charts.json`. Inequality and temperature data/plots remain archived and reproducible but are not rendered on Home. Edit `evidence_heading`, `evidence_intro`, `evidence_story_heading` and `evidence_story` in `home.json`; preserve factual consistency with the selected data window. The default message uses rounded verified endpoints (43.4% in 1990; 10.9% in 2022). Update it if the source window is deliberately changed.

`scripts/poverty_chart.py` creates original wide and compact SVG area charts directly from all 33 annual observations. It uses a zero-based percentage scale, unsmoothed segments and labels at selected actual years. The mobile variant changes layout/label density, not data. Run `scripts/prepare_charts.py` to reproduce both. Sources, caveats, an accessible table and CSV download remain in the evidence feature. Other homepage sections are preserved.

Latest evidence styling correction: use IOTA navy (#062B4F) and a fading navy fill, not the reference's mint palette. Remove visible axes/gridlines; pair the percentage and year directly beside each highlighted observation. Keep the original data and linear placement unchanged, with the description/table retaining measurement details. Position the introductory and concluding text tightly around the plot; stack safely on mobile.

## Historical and modern poverty views — latest revision

User approved separate series with a definition break. Historical: Moatsos cost-of-basic-needs reconstruction, 1820–2018, locally priced baskets, not a PPP-dollar poverty line. Modern: World Bank/OWID $3/day at 2021 PPP, 1990–2024; 2025–2026 nowcasts excluded. Never connect the series or describe them as one consistent definition. Keep measure notes visible, detailed citations inside expandable notes, and editable introductory/interpretation copy in home.json. Sky-blue #168AC2 line and #71C7EC fading fill supersede navy styling. Labels use actual observations at decades plus endpoints. The long historical plot scrolls horizontally on narrow screens to preserve labels; modern data retain a compact SVG. Both tables and CSVs remain available.

Current research-area ordering: Poverty → Hunger and Food Security → Inequality → Climate and Sustainability. Change the order of complete objects in categories.json, preserving IDs, asset paths and URLs; shared templates use that order.

## Research Areas and supplied institutional/contact information

The homepage Research Areas block uses the original four category images in the canonical order, on navy with equal white title panels. Category descriptions remain editable and available on Research/category pages; duplicated homepage disclosures were removed to place the institutional statement directly below the cards. `home.institutional_description` contains the owner's exact supplied text and displays centered on white immediately before the footer.

The owner supplied `info@iotainsights.org`, plus the `collaboration_emails` array containing `collaboration@iotainsights.org` and `research@iotainsights.org`. This array replaces the former singular collaboration_email field. `site.location` is a newline-separated address; `location_emphasis` identifies the line to bold. The supplied Department of Agricultural and Applied Economics / Texas Tech University address is now active, with location_confirmed true based on the owner's instruction. No email delivery test or independent address verification is implied. LinkedIn, Bluesky, Instagram, Facebook and X URLs are confirmed by the owner; unconfigured social icons are hidden.

## Publications layout revision
The Publications page displays five consecutive sections: Poverty, Hunger and Food Security, Inequality, Climate and Sustainability, and Other Areas. Search/filter controls are removed. Assign `other` for publications outside the four principal areas. The first category in each record determines its display section; additional categories remain metadata. Records appear once, newest first, with existing citations and download links. Empty sections show a short message; unpublished entries remain hidden.

Publications may now appear in every assigned category. Assign multiple category IDs when relevant; the first category retains the canonical publication anchor. Author names use regular weight. The December 20 supplied bibliography was transcribed from owner screenshots; missing abstracts and PDFs remain omitted.

## Research Team portraits
Team members follow their order in people.json. The Research Team grid uses five columns on desktop, three on tablet and two/one on small screens. Original supplied portraits are preserved under design-references/team-originals; delivery JPEGs are under src/assets/images. CSS crops images uniformly without altering faces. Names and portraits link to minimal generated profile pages. Missing interests and biographies are now optional and hidden, rather than fabricated. Sajia Tonny is prepared as an unpublished sixth entry until her portrait is supplied.

## Main-page banners
Research, Publications, People and About use the reusable page_banner macro. Edit the corresponding image in src/data/banners.json; existing page text stays in its original content source. Desktop banners are full width and 20rem (320px at default font size) high; mobile height expands to fit copy and the existing Publications search. The banner adds no links or text. Use text-free art and preserve the navy overlay for readable text.

## Optional visitor counter

Configuration: `src/data/visitor_counter.json` (`enabled: true`, with the previously approved live Worker endpoint). Set endpoint to the approved HTTPS Worker origin, not a route. No API keys belong in public JSON. The shared footer automatically limits the code to About and inherits copyright typography; do not enter counts manually. Calendar years come from server time. Update the privacy policy's disabled-state wording and actual start date only when activating. Setup and backup instructions: `backend/visitor-counter/README.md`.

### Counter now active — December 29, 2026

The endpoint and enabled flag are configured. Localhost preview is read-only and displays real production totals only on About; do not disable `preview_readonly` or add localhost to write origins. Edit privacy wording only to reflect actual operations. Future GitHub Pages origins need exact allowlisting before website launch. Earlier disabled-state instructions above describe pre-activation setup.

### Leadership awaiting a portrait

A confirmed leadership record can use `photo_pending: true` and `photo: null` while retaining its name, designation and genuine biography. It renders a linked text card and a profile without an empty image/sidebar. This exception does not apply to research-team cards. When the owner supplies a portrait, set its `photo` asset and clear `photo_pending`; the shared templates restore the photo layout automatically.

### Academic profile capsules

Set `academic_links_as_capsules: true` to group ORCID, `google_scholar`, `scopus` and `web_of_science` under the biography. Only supplied links appear. In this mode Google Scholar is omitted from the sidebar to avoid duplication. Otherwise existing profile link placement remains unchanged.


## Portrait delivery copies — December 31, 2026
`photo` points to a web-sized profile image; optional `photo_card` points to the lighter thumbnail used in the People grid. Both use the same authorized photograph. If `photo_card` is absent, cards fall back to `photo`. On macOS, run `.venv/bin/python scripts/optimize_portraits.py` after supplying a new portrait path; it archives a master locally, produces JPEGs with maximum long edges of 1200/640 pixels, removes nonvisual metadata, and updates the two paths. It does not crop, retouch or synthesize faces. Regular static builds use the committed delivery files and do not require macOS tooling. When changing a portrait manually, update or clear its old `photo_card` as well.


## Search metadata

Page titles/descriptions feed search metadata. Set optional `seo_title` in pages.json to change a search title without changing the visible heading. Profile metadata comes from published people records. `scripts/seo.py` generates structured data, sitemap.xml and robots.txt; do not hand-edit generated output or invent last-modified dates. Canonicals use https://iotainsights.org/. Follow SEO.md for Search Console verification and sitemap submission.
