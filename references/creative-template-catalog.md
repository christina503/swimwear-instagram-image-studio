# One-Image Creative Template Catalog

Use this catalog when one uploaded product image should generate several distinct Instagram creative posts. Each selected template produces its own 4:5 image. Never combine all templates into one contact sheet unless explicitly requested.

## Brand And Copy Contract

These rules override wording visible in any reference image:

- The only brand name is exact lowercase `berlook`.
- Use `swimwear` for the product/category whenever a generic product word is needed.
- The exact brand line is `berlook, be your look.` including lowercase and punctuation.
- Remove ChatGPT, Messages, Apple, competitor brands, store names, model/product names, prices, SKU codes, dates, URLs and copied slogans.
- Text may be omitted where it is decorative and cannot be rendered accurately, but required brand copy cannot be misspelled or approximated.
- Do not add sustainability, fabric, fit, support, UPF, performance or body claims without supplied evidence.

Reference screenshots are layout and mood evidence only. Their interface chrome, status bars, download buttons, carousel arrows, watermarks and original garments are excluded.

## Product Contract

The single current product image is the sole source of product identity. Record visible silhouette, color, print, straps, neckline, cutouts, ties, hardware, seams and trim. Preserve them in every primary product rendering.

- One-piece: keep it whole. Do not split it into a fictional top and bottom.
- Bikini/set: separated top and bottom views are allowed only when both components are visible in the source.
- Cover-up or accessory: adapt the generic word to `swimwear` in public copy but preserve the actual item's visible form.
- Secondary slots may use the same exact cutout, honest crops, outline studies, palette swatches or coordinating unbranded props. They are not additional SKUs.
- Never infer the back, alternate colors or hidden construction.

## Default Batch

When the user asks for “之前的创意贴 + 新增四个模板”, “全部创意贴模板”, or simply several different posts from one image, generate these seven independent outputs by default:

1. `coastal-styling-collage`
2. `binder-spec-sheet`
3. `studio-moodboard`
4. `summer-forecast`
5. `berlook-chat`
6. `coastal-emoji-vibe`
7. `my-bag-swimwear`

The first three use the existing styling and product-development guidance. The final four are defined below. `retail-line-sheet` is retired because it is too similar to `binder-spec-sheet`; do not generate it unless the user explicitly asks for that retired template by name. If generation limits prevent all seven in one run, continue sequentially and report completed/missing template IDs; do not silently reduce the set. A request naming specific templates selects only those templates.

## New Template 1: Summer Forecast

Visual specification: luminous blue weather-dashboard editorial with one translucent forecast panel, thin separators and aligned rows.

Create a polished blue summer forecast graphic inspired by a weather dashboard, without copying a real app UI. Use a luminous sky-blue gradient or softly blurred summer-sky photograph, one large translucent forecast panel, white typography and thin separators.

Required copy:

```text
SUMMER
84° | Sunny
berlook
SWIMWEAR FORECAST
berlook, be your look.
```

Use seven aligned rows. Place the faithful product cutout in one prominent row or center position. Fill other rows with honest product-detail crops and a restrained set of unbranded summer props such as a straw hat, sunscreen tube, drink, sandals and camera. These props are styling concepts. Use plausible decorative temperature values but do not imply live weather data. A one-piece remains one piece.

Reject: real weather-app logos, copied city forecasts, screenshot pagination, download buttons, product fragmentation, fake brand labels on props, unreadable temperatures or a product obscured by the panel.

## New Template 2: berlook Chat

Visual specification: spacious white mobile AI-chat conversation with right-aligned product/request bubbles, left-aligned response and a generic action row.

Create a clean editorial conversation layout that closely preserves the reference's white mobile AI-chat composition without copying an app name or logo. Use a white/off-white full-page phone-chat background, a compact top header labeled `berlook`, a rounded product-photo bubble near the upper right, one light-gray request bubble below it, the complete plain-text response below the request, and a small generic action-icon row under the response. Preserve the generous whitespace, right-aligned image/request bubbles, left-aligned response, and vertical rhythm of the reference.

Required copy:

```text
berlook
Make this swimwear breathtaking and increase the vibes.
Sorry, that’s not possible. It looks as though this image is already at its max capacity.
```

The product bubble must show the uploaded swimwear faithfully, preferably as an exact garment cutout or product-only crop so no reference person's identity appears. Keep typography large and exact. The refusal sentence is deliberately retained as template copy and must not be shortened, paraphrased, replaced by the slogan, or omitted. Generic bottom action symbols may suggest copy, audio, approval, disapproval, retry and share, but must not reproduce a named app's branded assets.

Reject: the word ChatGPT, OpenAI marks, another person's identity, missing or truncated response text, slogan substituted for the response, malformed punctuation, an invented alternate garment, a poster-like layout that no longer reads as a mobile conversation, or absent bottom action row.

## New Template 3: Coastal Emoji Vibe

Visual specification: photorealistic rocky cove behind a large original coastal-symbol picker panel.

Use a photorealistic coastal cove, rocky shoreline, pool or sparkling sea as full-bleed background. Center a large original message-and-symbol picker panel, visually inspired by an emoji keyboard but not a literal operating-system screenshot. Integrate the faithful product cutout as the hero symbol or a pinned product card within the panel. Surround it with a curated grid of unbranded coastal symbols: coconut, flower, drink, boat, wave, palm, starfish, shell, umbrella and anchor.

Required copy:

```text
berlook
what are the vibes for today?
hmm, i'm thinking...
swimwear
berlook, be your look.
```

Reject: copied OS glyph rows or app branding, status bars, keyboard controls, fake product variants, crowded composition, illegible text, or background/product lighting that looks pasted together.

## New Template 4: My Bag Swimwear

Visual specification: warm ivory shopping-bag or packing-list layout with a bold heading, compact message module and three horizontal study rows.

Create a warm ivory editorial shopping-bag or packing-list layout. Use a bold heading, a small branded message module and three horizontal content rows. All three rows must be truthful representations of the same product: primary cutout, visible detail crop/outline, and palette or styling study. Do not create three sellable products.

Required copy:

```text
MY BAG
berlook
okay... what are we getting from the new swimwear drop?
SWIMWEAR
SWIMWEAR DETAIL
SWIMWEAR PALETTE
berlook, be your look.
```

Do not show sizes, colors, quantity steppers, prices or stock status unless the user supplies verified values. Use thin rules, compact black typography and softly grounded product images. Label derivative rows clearly so the board reads as one product study.

Reject: Messages/Apple marks, fake sizes or color names, multiple invented SKUs, model identity copied from a reference, broken layout hierarchy or tiny unreadable labels.

## Generation Prompt Skeleton

```text
Use case: compositing
Asset type: berlook swimwear Instagram creative post, portrait 4:5.
Inputs: the current uploaded product is the sole product source of truth. The named template reference is layout/mood guidance only, not a source of products, identity, app branding or copy.
Template ID: [registered template ID].
Primary request: create one finished image following that template's composition and exact brand-safe copy.
Product invariants: [observed visible facts]. Preserve them in the hero product and all truthful derived views.
Brand copy: the only brand is exact lowercase “berlook”; use “swimwear” for the product/category; when a slogan appears it must be exactly “berlook, be your look.”
Truthfulness: secondary views are the same uploaded item, honest detail crops, outline/palette studies or unbranded styling props. They are not separate products or SKUs.
Constraints: no copied app/competitor branding, screenshot UI, status bar, watermark, carousel controls, fake price/size/claims, unsupported back view, alternate colorway or invented matching piece. Spell every required word exactly.
```

## Batch Files And QA

Create a unique run directory and save:

- `brief.json` with product invariants, selected template IDs, exact copy and unknown details;
- one prompt per template, or one structured prompt file with clearly separated template sections;
- one original download and one export manifest per generated image;
- `batch-manifest.json` mapping template ID, source result, 3072x3840 master, 1080x1350 publish file, native dimensions, resize/upscale status and QA result.

Inspect every result individually at full frame and close crop. Compare the product to the source, transcribe every rendered word, and verify no forbidden brand/app text remains. If exact text fails twice, regenerate the composition without lettering and add deterministic local typography. Do not mark the batch complete until each requested template is delivered or explicitly listed as unresolved.
