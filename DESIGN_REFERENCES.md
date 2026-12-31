# IOTA Insights — Design References

## Primary inspiration
[Opportunity Insights](https://opportunityinsights.org/) — reviewed December 12, 2026.

Use the reference for broad academic content hierarchy: a prominent lead area, mission and evidence, selected research areas, and organized footer information. Its current page includes What We Do, Selected Areas of Research, Updates, In the News, contact information, a mailing address, and a privacy policy link.

The user's requested dark, multi-column footer and image-led homepage are the design brief. The reference is inspiration only: do not copy its source code, branding, prose, charts, or imagery without appropriate rights.

The current reference's mission graph concerns intergenerational economic mobility. The three requested global graphs are specific to iota insights and require independently verified datasets; the reference is not their data source. The reference may change over time; the recorded user requirements take priority.

## Original adaptation for iota insights
| Element | Required adaptation |
| --- | --- |
| Branding | Use the supplied `IOTA Insights Torch Logo.png`; create a white footer variant later without overwriting the source. |
| Navigation | Home, Research, Publications, People, About, in that order. |
| Hero | A single large, full-width original or appropriately licensed image with three editable overlay text boxes and optional future hyperlinks. |
| Mission and evidence | Original What We Do copy introducing the independent research mission, followed by historical global poverty, global inequality, and global temperature rise graphs with citations. |
| Research imagery | Relevant, appropriately licensed or original images for Poverty; Hunger and Food Security; Climate and Sustainability; Inequality, each paired with its title and clickable link. |
| Footer | Dark multi-column layout with white logo, institutional description, contact details, collaboration email, social icons, provisional location, copyright, and privacy policy. |
| Omitted content | Exclude Updates and In the News. |

## Visual direction for later work
- Professional academic presentation with clear typography, generous spacing, and a strong heading hierarchy.
- Step 10 finalizes the logo-inspired navy, teal accents, neutral surfaces, system sans-serif UI, and Georgia editorial text. See DESIGN_SYSTEM.md for exact tokens and responsive layout rules.
- Maintain readable overlay text across hero image crops and screen sizes.
- Reflow research entries and footer columns for mobile; avoid horizontal overflow.
- Include meaningful alternative text, visible keyboard focus, sufficient contrast, and clear chart labels.

## Step 8.2 — User-provided screenshot references
The three screenshots attached to Step 8.2 are visual references, alongside [Opportunity Insights](https://opportunityinsights.org/). They are not IOTA personnel records or licensed assets for reuse. No local screenshot filenames are assumed.

### Research category screenshot
- Observed structure: spacious white background, a multi-column text grid, bold linked headings with directional arrows, thin colored divider lines, and short descriptions beneath each heading.
- Adapt that hierarchy into four clickable IOTA categories: Poverty; Hunger and Food Security; Climate and Sustainability; Inequality. Include a title and brief description for each, with a dedicated category subpage.
- Each category subpage supports completed research, ongoing research, working papers, and in-press papers.
- Reflow the grid for smaller screens; the reference's six entries and three-column arrangement do not require six IOTA categories or fixed mobile columns.
- Preserve IOTA's Home, Research, Publications, People, About navigation rather than adopting the screenshot's menu labels.

### Leadership screenshot
- Observed structure: dark section background, prominent section label with a thin accent rule, and aligned portrait cards with white text panels, bold names, and designation text.
- Adapt this into a dark Leadership section accommodating up to five actual people. Include photograph, name, designation, and research interests; make both name and photograph clickable to the profile.

### Research Team screenshot
- Observed structure: white section background, a labeled heading with an accent rule, consistently sized portraits, bold names, and designation text in a spacious grid.
- Adapt this into a white Research Team section accommodating up to ten actual people, with the same required card fields and profile links as Leadership.
- Both people grids must automatically reflow as researchers are added and across screen sizes. Do not display empty cards or reproduce the reference people's names, photos, roles, or affiliations as IOTA content.

### Publications and individual profiles
- No separate publication-list or individual-profile screenshot was supplied. Use an original design consistent with the shared IOTA branding, header, navigation, and footer.
- Organize publications by the four research areas and provide easy editing, categorization, and filtering. Support title, authors, year, journal, abstract, DOI, external link, and downloadable PDF where available.
- Prepare at least nine reusable individual profile pages later. Support full name, photograph, designation, affiliation, first-person About text, research interests, Google Scholar, ORCID, LinkedIn, personal website, CV download, selected publications, and other relevant information.
- Keep unused profiles unpublished and unavailable links hidden. Use real, supplied or verified researcher information and publications only.
- All layouts must be mobile responsive, statically hostable on GitHub Pages, and easy to expand. Use original code and appropriately licensed photographs and other resources.

## Data sourcing plan
Candidate providers to investigate later include the World Bank for poverty, the World Inequality Database for inequality, and NASA GISTEMP, NOAA, or HadCRUT for temperature. These are candidates, not verified or selected datasets.

For each selected dataset, retain provenance, licensing, definitions, time span, units, methodology, retrieval date, and transformation notes. Display proper citations near each graph. Never fabricate data or imply that incompatible series are directly comparable.

## Asset and placeholder register
| Item | Current status |
| --- | --- |
| Header logo | Supplied in project root as `IOTA Insights Torch Logo.png`; visually inspected in Step 09 and used unchanged in the Step 10 local preview. |
| White footer logo | Created in Step 11 using imagegen from the supplied logo; white on navy, original preserved. |
| Hero image | Single original editorial landscape created in Step 11; see IMAGE_PROMPTS.md. |
| Four research images | Original AI-assisted illustrations created in Step 11 and labeled as illustrations. |
| Social icons | Original inline SVG placeholders implemented; platform choices and destination URLs remain subject to confirmation. |
| Contact and collaboration details | Editable placeholders until confirmed; do not fabricate email addresses. |
| Location | 123, Agricultural Science Building, Texas Tech University, Lubbock, Texas, USA — subject to confirmation; no institutional affiliation inferred. |
| Privacy policy | Working footer link and local-preview policy implemented in Step 11; hosting/contact review required before launch. |

Maintain ASSET_CREDITS.md and IMAGE_PROMPTS.md with provenance, modifications, and attribution obligations. Step 11 adds original visual assets and cited chart datasets; no reference-site assets have been copied.

## Step 12 implementation mapping

The Research page now follows the supplied category screenshot through a spacious text-only grid, bold linked headings, accent dividers, and editorial descriptions. Its four links open dedicated category pages. The original illustrations from Step 11 are reused on those subpages, not copied from the reference website.

No Publications screenshot was supplied, so the library uses an original filter-sidebar/result-list layout aligned with the established colors and typography. Category pages show populated research-status groups; the publication list supports all four area assignments, filters, citations and available links. Empty collections and status groups do not contain invented paper cards. People screenshots remain guidance for Step 13, which is not started.

## Step 13 implementation — December 12, 2026

Reviewed https://opportunityinsights.org/ and the user-supplied Step 8.2 screenshots. Implemented their broad dark Leadership/white Research Team distinction, portrait hierarchy and generous spacing using the original IOTA navy/teal system and shared templates. Names, photographs, biographies and affiliations from the reference are not copied. Nine unpublished blank profile drafts await real content; responsive full-capacity rendering is tested with clearly synthetic temporary fixtures only.

## Step 14 — About and common footer

Applied the documented Opportunity Insights-inspired academic spacing, serif editorial copy, linked category hierarchy and dark multi-column footer through original IOTA templates. No specific About screenshot was supplied; the latest Step 14 brief defines its six content sections and four research areas. Institutional wording describes intended aims without invented history, affiliations or credentials.

## December 13 — single poverty evidence feature

The latest supplied screenshot inspires a spacious shaded area plot, highlighted section label, large editorial message and supporting interpretation. The reference chart is US intergenerational mobility; its figures and claims are not poverty data and are not reused. IOTA's feature uses the verified global extreme-poverty observations instead, with original messaging, visible units, citations and mobile-specific SVG layout. This request supersedes the earlier three-chart homepage requirement only; all other sections remain unchanged.

Latest evidence styling correction: use IOTA navy (#062B4F) and a fading navy fill, not the reference's mint palette. Remove visible axes/gridlines; pair the percentage and year directly beside each highlighted observation. Keep the original data and linear placement unchanged, with the description/table retaining measurement details. Position the introductory and concluding text tightly around the plot; stack safely on mobile.

## Historical and modern poverty views — latest revision

User approved separate series with a definition break. Historical: Moatsos cost-of-basic-needs reconstruction, 1820–2018, locally priced baskets, not a PPP-dollar poverty line. Modern: World Bank/OWID $3/day at 2021 PPP, 1990–2024; 2025–2026 nowcasts excluded. Never connect the series or describe them as one consistent definition. Keep measure notes visible, detailed citations inside expandable notes, and editable introductory/interpretation copy in home.json. Sky-blue #168AC2 line and #71C7EC fading fill supersede navy styling. Labels use actual observations at decades plus endpoints. The long historical plot scrolls horizontally on narrow screens to preserve labels; modern data retain a compact SVG. Both tables and CSVs remain available.
