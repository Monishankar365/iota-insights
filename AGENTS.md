# IOTA Insights — Project Instructions

## Scope and current stage
- Build an independent academic and research website branded **iota insights**, intended for **iotainsights.org**.
- Steps 8.1 and 8.2 are documentation only. Do not begin website coding, generate images, install dependencies, make commits, connect to GitHub, or publish until further instructions authorize that work.
- Steps 10–14 are authorized and complete: foundation, homepage, Research/category pages, Publications, People/profile system, About, and footer contact integration are implemented. Use Python/Jinja2, JSON content, and plain HTML/CSS as documented in TECHNICAL_DECISIONS.md. Step 15 integration testing is complete. Obtain the user's approval before Step 16. No GitHub connection or publishing is authorized.
- Read DESIGN_SYSTEM.md and CONTENT_GUIDE.md before extending the foundation. Build with `.venv/bin/python scripts/build.py`; use `--preview` only for the local component preview. Run the applicable checks documented in README.md.
- Preserve existing assets. The supplied logo is `IOTA Insights Torch Logo.png` in the project root.
- Consult `PROJECT_PLAN.md` for requirements and acceptance criteria and `DESIGN_REFERENCES.md` for design and sourcing guidance.

## Required homepage
1. **Header:** Use the supplied logo. Navigation order: Home | Research | Publications | People | About.
2. **Hero:** Create and use one large, full-width image, with three editable text boxes over it. Each box must support adding an optional hyperlink later.
3. **What We Do:** Introduce iota insights, its research objectives, and academic mission. Per the December 13 homepage revision, show only the global poverty graph in Evidence in Perspective, using a large responsive shaded area chart and evidence-based editorial message. Retain the source datasets for inequality and temperature as archived material, but do not display those graphs on the homepage. Use verified, reliable data and proper citations; never fabricate values.
4. **Selected Areas of Research:** Present Poverty; Hunger and Food Security; Climate and Sustainability; and Inequality, each with a relevant image, title, and clickable link.
5. **Footer:** Use a dark, multi-column layout with a white version of the supplied logo, institutional description, contact information, research collaboration email, social media icons, location, copyright, and privacy policy.
6. Exclude **Updates** and **In the News** sections.

## Research, Publications, and People requirements
- **Research:** Follow the supplied research category screenshot's general layout. Show four clickable categories: Poverty; Hunger and Food Security; Climate and Sustainability; Inequality. Each needs a title, brief description, and dedicated subpage supporting completed research, ongoing research, working papers, and in-press papers.
- **Publications:** Organize all academic publications by those four areas. Support title, authors, publication year, journal name, abstract, DOI, external link, and downloadable PDF where available. Make records easy to add, edit, categorize, and filter.
- **People:** Use a dark Leadership section accommodating up to five people and a white Research Team section accommodating up to ten. Each researcher card displays a photograph, name, designation, and research interests. Both name and photograph link to the individual's profile.
- **Profiles:** Prepare at least nine reusable individual researcher profile pages during implementation. Support full name, photograph, professional designation, affiliation, an About section in the researcher's own words, research interests, Google Scholar, ORCID, LinkedIn, personal website, downloadable CV, selected publications, and other relevant information.
- Do not display empty researcher cards, unused profiles, or unavailable links. Keep unused profile drafts unpublished and automatically reflow the layout as real researchers are added. Capacity requirements are not instructions to fabricate people.
- Do not fabricate researcher information, first-person biographies, affiliations, publications, or links. Use supplied or verified information and appropriately licensed resources.
- Maintain consistent header, navigation, footer, and branding across all pages and subpages. Ensure mobile responsiveness, GitHub Pages compatibility, and easily editable, expandable information using original code.

## Content and implementation rules for later development
- Treat https://opportunityinsights.org/ as design inspiration, not a template to copy. Produce original, professional academic design and writing.
- Make the website responsive on mobile, tablet, and desktop and compatible with GitHub Pages static hosting.
- Keep copy, image references, graph data, citations, navigation, and links easy to edit and maintain using the Step 10 architecture. Avoid duplicating shared templates.
- Use original or appropriately licensed code, images, fonts, and icons; document sources and attribution requirements.
- Use accessible navigation, meaningful image alternatives, readable contrast, keyboard-operable links, and accessible graph descriptions.
- Provisional location: **123, Agricultural Science Building, Texas Tech University, Lubbock, Texas, USA**. Mark it as subject to confirmation; do not infer university affiliation or endorsement.
- Keep unconfirmed contact information, collaboration email, and social URLs as clearly identified, editable placeholders. Do not invent working addresses or accounts.
- Preserve the original logo; create its white footer variant during the later implementation stage.
- Verify graph definitions, coverage, units, and source versions before plotting. Include source links and relevant methodological notes alongside graphs.
- Homepage charts use frozen snapshots under `data/sources/`. Reproduce them with `.venv/bin/python scripts/prepare_charts.py`; do not hand-edit chart values or silently refresh sources. See data/README.md. Run `tests/test_homepage.py` and the applicable browser checks after homepage changes.
- Keep research and publication records in their JSON collections. Only `published: true` records are displayed; validate them with scripts/catalog.py via the normal build. Synthetic test data belongs only in tests and temporary test output, never real content. See CONTENT_GUIDE.md for status groups, citations, PDF rules, and filters.

- People profiles are generated automatically from published JSON records; do not add duplicate profile manifest routes. Keep the nine blank drafts unpublished until genuine information is supplied. Follow CONTENT_GUIDE.md and run tests/test_people.py plus tests.people_browser after relevant changes. Synthetic researcher fixtures must stay in tests/temporary output.

- About copy in `about.json` is proposed editorial wording for owner review, not evidence of institutional history or affiliations. Keep contact emails and social URLs null until confirmed. Shared contact descriptions and provisional location status live in `site.json`. Run tests/test_about.py and tests.about_browser after relevant changes.

- Step 15 adds tests.site_audit for full-site link, image, reflow, axe accessibility and performance checks. See TESTING_REPORT.md and README.md for the pinned temporary axe script and coverage limits. Preserve frozen source data, verified contrast colors and original image assets when editing.

- Latest poverty scope: user approved separate historical (basic-needs reconstruction, 1820–2018) and modern ($3/day, 2021 PPP, 1990–2024) plots with a clear definition break. No joined line or PPP equivalence. Use sky-blue styling, approximately decennial labels, and no 2025–2026 nowcasts. See data/README.md for provenance; retain citations in expandable notes rather than prominent editorial text.

- Current research-area order everywhere: Poverty → Hunger and Food Security → Inequality → Climate and Sustainability. Use categories.json as the canonical order for cards, navigation, filters and publication tags.

- Latest owner-supplied content supersedes earlier footer placeholders: info@iotainsights.org; collaboration@iotainsights.org and research@iotainsights.org; and the address in site.json including Department of Agricultural and Applied Economics, Texas Tech University, 2500 Broadway St, Lubbock, TX 79409, USA. Homepage Research Areas has four original image cards on navy, white title panels, then the exact owner-supplied institutional description on white. No directors or researcher names in that description. Preserve the supplied wording.


## December 31 pre-deployment audit superseding notes
The current People collection contains 11 genuine profiles; blank drafts and incomplete editorial records were moved to an excluded local archive. Add new real records using the reusable template; do not restore empty cards. Footer social icons are rendered only when a URL is confirmed. Use the current acceptance commands in README.md; historical browser scripts may encode earlier UI requirements. Keep local archives, original uploads, credentials and tool/database state excluded from Git. Only `_site/` may be used as a future deployment artifact. Step 16 remains unapproved.


## Step 16 authorization — December 31, 2026
Owner authorized GitHub repository setup for `Monishankar365/iota-insights`, GitHub Actions and free GitHub Pages. Request explicit approval before public upload or publication. Create the repository privately and empty during preparation where access permits. Custom-domain connection and Step 17 remain unauthorized. Mark Step 16 COMPLETE only after deployment and live verification succeed.
