# Step 11 image-generation record

Method: built-in `image_gen` tool through the imagegen skill; no CLI/API-key fallback. Generated artwork is illustrative, not documentary evidence. Image subjects were reviewed before use. The supplied source logo remains unchanged.

## Saved assets

| Asset | Final website file |
| --- | --- |
| Single hero landscape | `src/assets/images/hero-landscape.jpg` |
| Poverty illustration | `src/assets/images/poverty.jpg` |
| Food security illustration | `src/assets/images/food.jpg` |
| Climate illustration | `src/assets/images/climate.jpg` |
| Inequality illustration | `src/assets/images/inequality.jpg` |
| White footer logo on navy | `src/assets/images/logo-white.png` |
| Optimized supplied header logo | `src/assets/images/logo-header.png` |

Generated PNG masters are stored in `data/illustration-originals/`; the original header logo is at the project root. JPEG conversion and delivery-size resampling use macOS `sips`; they do not change subjects or create chart data. The first transparent-logo attempt was rejected for visible artifacts and is not used in the website.

## Hero prompt

Use case: illustration-story. Asset type: one wide full-width website hero for IOTA Insights, an independent academic research initiative on poverty, food security, inequality and sustainability. Create a sophisticated editorial landscape illustration, panoramic 3:1 composition: a river winds from cultivated agricultural fields and a small rural settlement in the foreground toward a modest city on the distant horizon, a few clean energy wind turbines integrated into distant hills, people small and incidental rather than portraits. Visually coherent single landscape, not a collage or split panels. Refined tactile printmaking / painterly editorial style with subtle paper grain and realistic geography, deep navy and muted blue-green shadows, warm ochre cultivated fields and soft pale morning sky. Calm, intelligent, human-centered academic tone. Darker lower foreground suitable for three HTML overlay text boxes placed later. No text, lettering, logos, charts, borders or watermark. Wide landscape image.

## Research-card prompts

Each prompt uses this exact prefix: “Use case: illustration-story. Asset: landscape research-area card for an independent academic website.” Then the respective scene below, followed by this exact suffix: “Create an original refined editorial illustration with tactile printmaking grain, muted ochre, navy and teal palette, natural soft light and thoughtful realistic composition, 4:3 landscape. No words, logos, charts, borders or watermarks. This is illustrative art, not a documentary photograph.”

- Poverty: “A dignified small-town neighborhood and local street market, modest homes, a community water point and people walking to work, no distressed close-up faces or stereotypes. Theme livelihoods and access to essential services.”
- Food: “A close view across golden grain and green crop rows, a few hands gently holding harvested grain in the foreground, cultivated landscape behind. Theme food security and agricultural livelihoods.”
- Climate: “A watershed landscape with forested slopes, river and a small distant wind-energy installation under changing clouds. Theme climate resilience and sustainability.”
- Inequality: “An elevated view of one city where dense modest residential blocks and taller commercial buildings share the same streets and transit line. Theme unequal access to economic opportunity, no charts or text.”

## Final footer-logo prompt

Edit target: `IOTA Insights Torch Logo.png`. Transparent background: false.

Precise logo color variant, not a redesign. Use the attached logo as the exact source shape. Make its navy torch, navy lowercase lettering 'iota insights', and gray divider all uniformly pure white (#FFFFFF). Change the entire background to perfectly flat solid dark navy #062B4F. Preserve the original typography, relative alignment, torch dot pattern, spacing and geometry. All white letter shapes must be clean SOLID FILLS with sharp antialiased edges, NO holes inside strokes, no distress, no speckles, no noise, no texture, no shadows, no glow. Solid navy inside natural letter counters only. Crop outer margins reasonably close with a small even padding. A clean corporate logo ready for a website footer.

## Research page photographic illustrations — December 20, 2026
Built-in image_gen used; four separate original generations. Reference screenshots were visual inspiration, not copied assets. Generated scenes are fictional/conceptual, not documentary evidence. Delivery files are JPEGs resized to 1200 × 800 with sips, quality 82. Original PNGs remain in the generator output directory.

Final prompt set:
- Poverty: original photorealistic horizontal 3:2 editorial image; two fictional South Asian children, younger girl and older boy, modest worn clothing in an economically deprived neighborhood with weathered homes. Compassionate, dignified candid portrait, natural daylight. Hands relaxed down; no pointing fingers or gestures. Faces in upper half, lower area for title overlay. No text, logos, borders or UI.
- Hunger: original horizontal 3:2 black-and-white photorealistic editorial illustration; fictional African children in simple clothes at community food distribution, a child extending open hands toward a food bowl. Respectful, non-graphic, no nudity, exaggerated emaciation or injuries. Natural photographic lighting, lower title-overlay area. No text, logos, UI or borders; illustrative scene, not event documentation.
- Inequality: original photorealistic horizontal 3:2 aerial urban landscape; informal brick homes contrast with affluent high-rise neighborhoods, green tropical hills and distant coast. Invented city inspired by Brazilian geography. Bright daylight, realistic architecture, lower overlay area. No text, logos, labels, borders or UI.
- Climate: original horizontal 3:2 photorealistic conceptual landscape; cracked dry earth and parched grasses on left transition to green meadow on right. Warm drought sky transitions to blue sky and clouds. Low horizon, atmospheric depth and realistic textures. No text, labels, logos, borders or UI.

Final project assets:
- src/assets/images/research-poverty-photo.jpg
- src/assets/images/research-hunger-photo.jpg
- src/assets/images/research-inequality-photo.jpg
- src/assets/images/research-climate-photo.jpg

The categories.json research_image field controls Research page images independently from homepage illustrations.

## Replacement: sketches of supplied originals
The owner rejected the photographic generations and supplied the original four reference images again. Built-in image_gen editing mode was used with all four attached references, selecting one target per call. Common prompt: convert the exact supplied photograph into a refined hand-drawn graphite pencil and charcoal sketch on subtle ivory paper, with fine cross-hatching, delicate shading and a subtle cool navy graphite tone. Preserve original composition; remove image-viewer controls and screenshot borders; add no text, labels or objects. Output one landscape sketch matching the set.

Target instructions:
1. Poverty: first reference, two children (girl left, boy right). Preserve faces and surroundings; lower the boy's pointing hand naturally out of view.
2. Hunger: second reference, children reaching out. Preserve grouping, faces, gestures and composition; non-graphic.
3. Inequality: third reference, informal homes, modern apartments and hills. Preserve city layout and perspective.
4. Climate: fourth reference, cracked earth transitioning to grass, warm-to-blue sky. Preserve the split landscape composition.

Final delivery filenames: src/assets/images/research-poverty-sketch.jpg, research-hunger-sketch.jpg, research-inequality-sketch.jpg and research-climate-sketch.jpg. JPEG delivery derivatives use sips at maximum width/height 1200px and quality 85; source generated PNGs remain preserved. These supersede research-*-photo.jpg on the Research page only.

## Main-page banners — December 20, 2026
Built-in image_gen produced four original 3:1 panoramic editorial illustrations. Shared prompt: refined painterly artwork with fine hand-drawn detail, subtle canvas texture, muted navy-blue, natural green and golden sunlight, consistent with the homepage. Quiet darker left half for existing HTML copy, shallow 300px-high crop. No text, lettering, logos, watermarks, borders or interface elements.

Scene prompts:
- Research: expansive rural/urban landscape, fields, river, coastal settlements, distant city and a few field researchers collecting observations on the right; interdisciplinary poverty, food security, inequality and sustainability research.
- Publications: academic reading room, desk with open journals, papers, notebooks and books on the right, bookshelves and warm window light, green landscape outside; scholarship and evidence, no readable writing.
- People: fictional diverse adult researchers around a table by large windows, on the right, notebooks and field maps, green landscape; teamwork and mentorship, no actual staff likenesses.
- About: village, fields, river, trees and distant city under morning light, a curving path and tiny figures on the right; equitable human development and sustainability.

Delivery paths: src/assets/images/banner-research.jpg, banner-publications.jpg, banner-people.jpg, banner-about.jpg. JPEG delivery copies are optimized with sips to 1800px maximum dimension, quality 80. Image references are editable in src/data/banners.json; all displayed text remains in existing content sources.
