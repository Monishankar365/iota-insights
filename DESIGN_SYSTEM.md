# Visual identity — Step 10

## Direction

Academic, spacious, and evidence-led. Preserve the supplied navy torch and lowercase iota insights wordmark. The reference screenshots inform broad typography hierarchy, fine divider lines, category grids, dark Leadership framing, and white Research Team framing. The site uses its own palette, spacing, layouts, and code.

## Color tokens

| Token | Value | Use |
| --- | --- | --- |
| Navy | `#062B4F` | Logo-inspired primary identity, headings, buttons, dark sections/footer |
| Ink | `#172B3A` | Main body text |
| Teal | `#06736E` | Links on white/mist, category rules, accents, light-surface focus rings |
| Light teal | `#6DD4C7` | Links and focus rings on navy |
| Muted | `#526472` | Secondary text on white |
| White | `#FFFFFF` | Primary page and card surface |
| Mist | `#F3F6F7` | Alternate section surface |
| Line | `#D4DFE3` | Decorative borders on light surfaces |

Navy is selected to harmonize with the supplied raster logo, not claimed as an exact official brand specification. Teal adds a restrained research-navigation accent. Thin decorative line color is not used for body text. Automated contrast checks cover the six normal-text foreground/background pairings in the foundation, all at least 4.5:1.

## Typography

- Headings/navigation/metadata/body: system sans-serif stack `-apple-system, BlinkMacSystemFont, Segoe UI, Arial, sans-serif`.
- Editorial introductions/descriptions: `Georgia, Times New Roman, serif`.
- Body: 16px equivalent, 1.65 line height. Editorial: 22px equivalent, 1.55 line height.
- H1: fluid 40–76px; H2: 28–40px; H3: 22px. Headings have compact 1.15 line height.
- Long-form text measure: at most 68 characters. Eyebrows use small uppercase letters and modest tracking.
- Use installed fonts; no font downloads, licensing dependency, or network latency. Preserve browser zoom and user font settings with rem-based sizing.

## Space and composition

- 4px-based scale: 4, 8, 12, 16, 24, 32, 48, 64, 96px equivalents, represented as CSS variables.
- Content maximum width: 76rem (1216px at default settings).
- Horizontal page gutters: 24px desktop, 16px small screens. Section spacing: fluid 48–96px.
- Use strong alignment, whitespace, fine rules, mostly square corners, and no decorative card shadows.
- Category grid: two columns, one below 40rem. Future homepage area cards may reuse these components.
- People grid: automatic fitting columns with minimum 13rem card width, shrinking to one column without overflow. Portrait ratio 4:5, object-fit cover. Actual crop review is required when portraits arrive.
- Leadership: navy section with white cards. Team: white section. Profile: portrait/link column and larger editorial column; stacked below 40rem.
- Footer: three columns, two below 60rem, one below 40rem.
- Navigation switches to keyboard-operable native disclosure below 60rem. It functions without JavaScript. Controls use at least 44px vertical targets.

## Logo and imagery

Preserve `IOTA Insights Torch Logo.png` unchanged. Step 11 serves a resized derivative in the header and an imagegen-created white-on-navy variant in the footer, assigned with `site.footer_logo`. Do not invert the entire light-background image. See IMAGE_PROMPTS.md for provenance.

Future hero: one full-width image, three editable overlay boxes, readable contrast across crops. Research imagery: relevant and licensed/original. No imagery is copied from the reference screenshots and no research chart values are invented.

Step 11 implements that hero and four research-area illustrations. Desktop overlays use a three-column grid; at 45rem and below they stack over the same single image. Research cards use four columns, two at 65rem, and one at 25rem. Charts use three columns on desktop and a stacked layout on smaller screens. Rust `#A34B2F` distinguishes the temperature series; labels and accessible data prevent color-only interpretation.

## Research and Publications — Step 12

Research uses a spacious text-only two-column category grid with bold linked titles, teal divider rules, and serif descriptions, stacked below 45rem. Category detail pages combine the existing original illustration with the editorial introduction, then a research-area navigation column and status-grouped records. Empty status groups have no heading or placeholder card.

Publications uses a 16rem filter sidebar and flexible results column, stacked below 45rem. All native controls have visible labels and at least 44px height. Records use clear title/author/journal hierarchy, compact area tags, expandable abstract/citation text, and explicit DOI/PDF links. Neutral empty states distinguish an unpopulated library from a filtered query with no matches. Responsive and shared branding styles stay in site.css.

## Accessibility and verification

Semantic landmarks, skip link, visible focus, active-navigation state when routes exist, native disclosure controls, meaningful logo/profile alternatives, reduced-motion respect, and automatic text wrapping are foundational conventions. Test real page content again in later steps; passing a component preview does not certify pages not yet built.

## Step 13 — People implementation

People now renders the navy Leadership and white Research Team sections with teal heading rules, automatically fitting portrait grids, names, designations and interests. Portraits and names share each individual's generated profile destination. Profiles use a portrait/link column, readable biography column, People breadcrumb and optional content sections. Empty groups use one editorial message without blank cards. Actual portraits and crop approval remain pending genuine content.

## Step 14 — About

About uses the shared typography, navy/teal palette and alternating white/mist editorial sections. Mission/vision and philosophy/approach use paired columns that stack below 45rem. A numbered objectives list and shared research category cards provide clear hierarchy. The closing collaboration link leads to the common footer. No new imagery or external fonts are required.

## Step 15 accessibility refinements

Darkened functional teal to #06736E for normal-text contrast on both white and mist. Research index categories use level-two headings, while categories within named sections retain level three. Social placeholder icons have explicit image semantics. The logo and hero grid respect narrow containers with enlarged text.

## Single poverty feature — December 13 revision

Evidence in Perspective uses a centered editorial introduction, a pale-teal highlighted label and one large zero-based area chart. A two-column interpretation/source panel stacks on mobile. Separate wide and compact SVG views use the same verified data; selected-year annotations and a faded fill follow the latest supplied reference without reusing its mobility data. Other homepage sections remain unchanged.

Latest evidence styling correction: use IOTA navy (#062B4F) and a fading navy fill, not the reference's mint palette. Remove visible axes/gridlines; pair the percentage and year directly beside each highlighted observation. Keep the original data and linear placement unchanged, with the description/table retaining measurement details. Position the introductory and concluding text tightly around the plot; stack safely on mobile.

## Historical and modern poverty views — latest revision

User approved separate series with a definition break. Historical: Moatsos cost-of-basic-needs reconstruction, 1820–2018, locally priced baskets, not a PPP-dollar poverty line. Modern: World Bank/OWID $3/day at 2021 PPP, 1990–2024; 2025–2026 nowcasts excluded. Never connect the series or describe them as one consistent definition. Keep measure notes visible, detailed citations inside expandable notes, and editable introductory/interpretation copy in home.json. Sky-blue #168AC2 line and #71C7EC fading fill supersede navy styling. Labels use actual observations at decades plus endpoints. The long historical plot scrolls horizontally on narrow screens to preserve labels; modern data retain a compact SVG. Both tables and CSVs remain available.

## Homepage Research Areas revision

Navy section with centered white heading and four equal image cards. Original illustrations retain 4:3 crops; white title panels use centered Georgia typography. Four columns on desktop, two at tablet widths and one on small screens. The owner's institutional statement follows on white in centered serif type, then the common dark footer.
