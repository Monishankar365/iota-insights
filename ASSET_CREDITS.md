# Asset and dependency record

| Resource | Source and usage |
| --- | --- |
| IOTA Insights Torch Logo.png | User-supplied root asset, authorized for this site's branding. Original unchanged; copied into generated output. No third-party license inferred. |
| Site templates, CSS, build code | Original code created for this project. No reference-site code copied. |
| Fonts | Local system fonts only; no font files redistributed. |
| Reference screenshots | Supplied in conversation for visual guidance only. Not redistributed as website content. |
| Opportunity Insights | https://opportunityinsights.org/ — design inspiration, not an asset source. |
| Jinja2 3.1.6 | https://pypi.org/project/Jinja2/3.1.6/ — BSD-3-Clause; build-only dependency. |
| MarkupSafe 3.0.3 | https://pypi.org/project/MarkupSafe/3.0.3/ — BSD-3-Clause; build-only dependency. |
| Playwright | Optional local browser-test tooling; not shipped in generated site. Its installed package includes license notices. |

## Step 11 additions

- Hero and four research-area illustrations: created for this project using the built-in imagegen tool. AI-assisted illustrative artwork, not documentary photos. Exact prompts, final filenames, and processing are recorded in IMAGE_PROMPTS.md. Original masters are retained outside the served assets.
- White-on-navy footer logo: generated from the user-supplied source through imagegen and visually reviewed. Header derivative: resized from the original using `sips`; original preserved.
- Social placeholder icons: original inline SVG glyphs for LinkedIn, X, and YouTube. No downloaded icon library or unconfirmed account URL is used. They indicate editable platform placeholders, not confirmed accounts or affiliations.
- Charts: original SVG plotting code. Data: World Bank PIP via Our World in Data, World Inequality Database via Our World in Data, and NASA GISS/GISTEMP v4. Citations, access date, licenses, source snapshots, transformations, and checksums are in data/README.md and the generated public source notes. Sources and download links also appear on the homepage.

Portrait assets and any additional media for later pages remain pending. No assets or source code were copied from Opportunity Insights.

## Step 15 delivery optimization

Created delivery-only JPEG derivatives with macOS `sips`; artwork and original assets are preserved. `hero-1280.jpg` (1280px, quality 65) and `hero-1920.jpg` (1920px, quality 70) derive from hero-landscape.jpg and are selected via responsive srcset. `logo-header-web.jpg` (480px, quality 80) and `logo-white-web.jpg` (600px, quality 80) derive from existing PNG variants. These are format/size optimizations, not new artwork or branding.

axe-core 4.10.3 (Mozilla Public License 2.0) is downloaded to a temporary file for local accessibility testing only; it is not redistributed with the site. Source: https://cdnjs.cloudflare.com/ajax/libs/axe-core/4.10.3/axe.min.js.

## Research page image cards
Four original AI-generated photographic illustrations created with built-in image_gen on December 20, 2026: research-poverty-photo.jpg, research-hunger-photo.jpg, research-inequality-photo.jpg and research-climate-photo.jpg. Fictional people and conceptual scenes; no real event or research finding is asserted. User screenshots supplied composition inspiration only. Prompt set and delivery details are in IMAGE_PROMPTS.md. Homepage illustrations are preserved.

## Research sketches replacing generated photographs
The active Research card artwork is now a pencil/charcoal transformation of the four user-supplied reference images, using built-in image_gen. These are derivative sketches of the supplied photos, not newly photographed scenes or independently sourced originals. Source screenshots are preserved in design-references/research-originals/; photographer/licensing details were not supplied. Prior generated photographs remain archived but are no longer selected. The poverty sketch removes the requested pointing gesture, and image-viewer controls are removed from all sketches.

## Main-page banners
banner-research.jpg, banner-publications.jpg, banner-people.jpg and banner-about.jpg are original built-in image_gen illustrations, created December 20, 2026. The People artwork depicts fictional collaborators, not actual staff. Source PNGs are preserved in the generation output directory; optimized delivery JPEGs are stored in src/assets/images. Prompt set and paths: IMAGE_PROMPTS.md.

## Owner-supplied academic logos — December 30, 2026

Google Scholar icon and Scopus wordmark provided in chat for academic profile links. Original images retained under design-references/academic-logos; displayed via src/assets/images/google-scholar-icon.png and scopus-wordmark.png. Brand marks identify their respective services; no affiliation or endorsement is implied.

Web of Science icon and wordmark supplied by the owner on December 30, 2026 for the academic profile link. Originals retained in design-references/academic-logos; corresponding PNGs served from src/assets/images.

Scopus wordmark replacement supplied December 30, 2026: scopus-wordmark-v2.png; original retained in design-references/academic-logos.

web-of-science-wordmark-clean.png: image-tool cleanup of the supplied wordmark to remove the dark screenshot corner, December 30, 2026. Original wordmark retained.

Subrata Paul portrait supplied by the owner December 30, 2026; original preserved under design-references/team-originals and used on Leadership and his profile.

Joydeb Garai portrait supplied by the owner December 31, 2026. Original preserved under design-references/team-originals and used on Leadership and his profile.

Fahmida Akter Oni portrait supplied by the owner December 31, 2026. Original preserved under design-references/team-originals and displayed on Leadership and her individual profile.


### December 31, 2026 — Pre-deployment asset hygiene
Unused image versions moved to excluded `.local-archive/unused-images/`; original supplied artwork and design references remain local and excluded from Git. EXIF/IPTC/comment metadata removed from public web copies without decoding or re-encoding their pixels; ICC color profiles and APP11 provenance blocks retained. Current profile portraits and academic logos remain the owner-supplied assets.


### December 31, 2026 — Portrait delivery optimization
The eleven owner-supplied portraits now have compact profile and card JPEG copies. Changes are limited to encoding and delivery resolution; faces, framing and CSS crops are preserved. Original web sources remain in excluded `.local-archive/portrait-masters/`, with original uploads also retained locally.
