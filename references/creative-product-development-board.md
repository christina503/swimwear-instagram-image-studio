# One-Image Product Development Boards

Use this route when the user wants to upload only one product photo and automatically receive an editorial product-development post like these public Instagram references:

- `https://www.instagram.com/p/DfiYIhrRE3V/` — ring-binder design sheet with product families, handwritten annotations and collection notes.
- `https://www.instagram.com/p/De0OKCWGnBQ/` — clean retail line sheet with a centered collection title, aligned product rows, names and price-like metadata.
- `https://www.instagram.com/p/DficN98uPsy/` — tactile studio moodboard with taped sketches, color/fabric swatches, garment-on-hanger presentation and Polaroid-like detail crops.

The references establish a design language only. Do not reproduce their brand names, logos, proprietary product shapes, exact copy, prices, website addresses, or screenshot UI. Do not download or package their media as skill assets.

## Input Contract

Require exactly one current product image at minimum. It is the sole product source of truth. A second reference is not needed for normal use.

Visually record:

- product category and whether it is isolated, flat lay, mannequin, model-worn or lifestyle photography;
- visible front silhouette, neckline, strap/sleeve count, leg line, coverage, openings, seams and trim;
- print, main colors, accent colors, hardware, ties, fasteners and branding;
- visible fabric behavior, texture and construction details;
- occluded or absent areas, especially the back, lining and interior construction.

If a person is visible, isolate the garment by default. Do not reproduce their identity. If clean isolation is unreliable, retain one small source-photo crop as evidence and derive the remaining views from visible garment facts.

## Core Transformation

Turn the single product into a coherent board containing several representations of the same item:

- one dominant faithful product cutout or hanger presentation;
- one simplified fashion illustration or neutral mannequin rendering based only on visible construction;
- one front technical outline or silhouette diagram;
- two to four palette/fabric swatches sampled from the product's actual visible colors or print;
- two to four close detail crops from the uploaded image, such as neckline, print, seam, tie or hardware;
- short neutral annotations that describe visible features only.

These are design-study views, not separate products or promised variants. Do not create alternate colors, coordinated bottoms, accessories, prices, fabric composition, performance claims, measurements or a rear view unless supplied by the user.

## Automatic Style Selection

Choose a board based on the input and request. If the user says only “生成同款创意贴,” select the most suitable style rather than asking.

### A. Binder Spec Sheet

Best for launches, color stories and product features.

- portrait 4:5, photographed open ring-binder or black-edged notebook;
- warm white graph/paper sheet, slight real wrinkles and binder hardware visible along one edge;
- clean product studies aligned in two or three horizontal bands;
- black pen arrows, circles, stars and short handwritten notes;
- optional neutral collection title based on product category, never a copied competitor title;
- restrained highlighter or marker accents sampled from the product palette.

With one product, show the same real item as cutout, outline, construction/detail crops and palette study. Do not manufacture a row of fake colorways.

### B. Retail Line Sheet

Best for a clean catalog, launch planning or “plan your buy” feeling.

- portrait 4:5, warm off-white/very pale blush canvas;
- compact hand-lettered or retro display title at top, customized to the user's product/category;
- precise invisible grid with generous margins;
- one dominant faithful product, plus outline, front-detail and fabric/palette studies in smaller aligned cells;
- small centered neutral labels beneath each cell;
- optional date/category only when supplied or safely generic;
- no invented prices, SKU names, discount or website.

Keep the visual rhythm of a merchandise line sheet without suggesting that the derivative views are separate purchasable items.

### C. Studio Moodboard

Best for fashion-development storytelling and tactile realism.

- portrait 4:5, warm beige corkboard/paper studio surface;
- main product naturally hanging from a simple wood hanger or presented as a crisp cutout;
- taped fashion sketch and front technical pattern sheet;
- two or three real-looking fabric/color swatches derived from the product palette;
- overlapping Polaroid-like close crops showing visible garment details;
- dried flower, ruler, pencil or black clothing rail only when they support the composition;
- subtle tape, paper shadows and contact shadows with a physically believable layer order.

Do not use a hanger for a product whose construction cannot hang naturally. Keep decorative props subordinate.

## Text Policy

The shared creative brand contract applies: the only brand is `berlook`, the generic product/category word is `swimwear`, and any slogan must be exactly `berlook, be your look.`. Never retain a reference brand or product name.

Default to minimal original English copy suitable for an international swimwear audience. Use only verifiable or neutral supporting labels, for example:

- product/category title: `BERLOOK SWIMWEAR`, `SWIMWEAR STUDY`, `SWIMWEAR DEVELOPMENT`;
- visible construction: `adjustable shoulder ties`, `front cutout`, `contrast binding`, `shell print`;
- neutral labels: `front view`, `detail`, `palette`, `fabric study`, `silhouette`.

Do not copy wording visible in the references. Do not invent technical material composition, support level, UPF rating, sustainability claims, manufacturing notes, launch dates, price or measurements. If the user supplies exact copy, reproduce it exactly after applying the brand contract, and verify every character.

## ChatGPT Website Prompt Skeleton

```text
Use case: compositing
Asset type: fashion product-development editorial board for Instagram, portrait 4:5.
Input: the single attached image is the sole product source of truth. Do not use it as an identity reference and do not invent additional products.
Primary request: transform this one product into a [binder spec sheet / retail line sheet / studio moodboard] containing several clearly related design-study views of the same item.
Product invariants: [observed visible facts]. Preserve these exactly in the dominant product view and all derived views.
Board contents: one faithful product cutout or hanger view; one simplified front fashion/technical outline; [2-4] visible-detail crops; [2-4] palette/fabric swatches sampled from the actual product; minimal neutral annotations about visible details.
Art direction: [selected style details]. Editorial, tactile, believable paper/fabric texture, clean hierarchy, subtle physical shadows, polished fashion-development presentation.
Truthfulness: all secondary elements are representations of the same uploaded item, not separate SKUs or real alternate colorways. Do not create an unsupported back view, matching pieces, accessories, prices, measurements, fabric composition, claims or dates.
Text: [exact supplied copy or a short original neutral title and verified visible-feature labels]. Spell all text correctly.
Constraints: no competitor brand, copied reference wording, fake logo, watermark, browser UI, Instagram interface, carousel arrow, screenshot border or unreadable pseudo-text.
```

## Fidelity And QA

- Compare the dominant item and every sketch against the input: silhouette, neckline, straps/sleeves, cutouts, print, edge treatment, ties, hardware and proportions.
- Confirm all swatches come from colors visibly present in the product; a fabric-like swatch is a visual color/texture study, not a material claim.
- Confirm detail crops correspond to actual visible areas in the input rather than generated imaginary construction.
- Confirm the board reads as one product explored in several ways, not a collection of products for sale.
- Check hands/people only if the source-photo crop is retained; otherwise prefer product-only visuals.
- Inspect every generated word. If text remains corrupted after two targeted corrections, generate the board without text and add deterministic typography locally.
- Remove competitor wording, brand marks, prices, web addresses, UI and watermarks.

Record `creative_submode`, selected board style, product invariants, derived-view mapping and all unsupported/unknown details in `brief.json`.
