# Mode Prompts And Checks

Replace bracketed fields with visually inspected facts. These templates are text prompts, not tool parameters. Read only the requested mode.

## Quote

Use an expansive deep-teal ocean scene with tiny sun reflections, intimate white handwriting and ample breathing space. Connect swimwear through coastal rest, self-acceptance and confidence; do not force a swimsuit/model into this mode unless requested. Prefer one short thought, 8-18 words, in 2-4 lines; exact user copy takes precedence. Avoid body shaming, medical promises and false attributions.

```text
Use case: ads-marketing
Asset type: swimwear brand Instagram quote post, portrait 4:5
Primary request: a photorealistic ocean photograph for a quiet coastal quote post.
Scene: naturally rippling deep teal-blue sea, small realistic sun glints and fine water texture. No horizon required.
Composition: full-bleed water with calmer visual texture in the central region reserved for later text; no inset frame.
Lighting: realistic coastal daylight, inviting but not neon or excessively dark.
Text: none; typography will be added separately.
Constraints: no people, boats, logos, watermark, UI or decorative objects; not a flat color fill.
```

Overlay exact selected text with `export_post.py --quote-file ... --font ...`. Preserve punctuation and spelling. Never overlay a second quote over existing lettering. If native typography is used, specify exact text, white handwriting, central placement and verify every character visually.

## Creative

First classify the creative request:

- `styling-collage`: invent a new supporting composition around the real product using the textual specification below.
- `template-lock`: the user supplied a poster and explicitly wants its wording, background pattern and product arrangement preserved. Read `references/creative-template-lock.md`, attach both the template and actual product images, and replace product zones only. Do not apply the styling-collage layout to a template-lock request.
- `product-development-board`: the user uploads one product image and wants a design sheet, product plan, studio moodboard or output like the three saved Instagram links. Read `references/creative-product-development-board.md`. One product image is enough; no separate style image is required.
- `multi-template-batch`: the user supplies one product image and asks for several different creative posts, all saved templates, or one/more forecast, branded chat, emoji-vibe or bag/cart layouts. Read `references/creative-template-catalog.md`. Produce separate image files, not one contact sheet.

For `styling-collage`, use a blue-water photographic top band, white lower canvas, dominant swimsuit, complementary wrap skirt/accessories, restrained coastal detail photos and minimal type. Do not copy screenshot controls, titles, descriptions or specific third-party items from user references.

```text
Use case: compositing
Asset type: swimwear styling Instagram editorial collage, portrait 4:5
Input images: Image 1 is the actual swimsuit and sole product source of truth. Image 2 is layout guidance only, not a product or wording source.
Primary request: create an elegant coastal styling post around Image 1.
Product invariants: [observed color, neckline, strap count, seams, cut, texture, print placement, ties, hardware, branding]. Do not redesign or substitute this swimsuit.
Composition: airy white editorial canvas; blue water photographic header around one quarter height; the swimsuit is the central focal object; a coordinated wrap skirt, unbranded bag and one jewelry pairing with believable scale and tidy spacing. Small coastal photographic accents only when useful. All main pieces remain legible without overlap obscuring the swimsuit.
Text: [one original brief title, optional short neutral labels, or no text].
Style: high-end product photography and polished cutout compositing; crisp edges, real fabric texture and gentle contact shadows.
Constraints: no unsupported claims, prices, copied slogans, fake branding, UI, watermark, or dense explanatory paragraphs. Accessories are styling concepts, not claimed inventory.
```

If generated product fidelity fails, use the exact uploaded-product cutout with generated surroundings. Do not warp/recolor it. Compare original and result side by side, including strap count, trim, cut, pattern, hardware and proportions. Never invent hidden construction.

For `template-lock`, acceptance is stricter: compare exact copy, motif density, grid geometry, caption baselines and every product replacement zone. A single product photo does not authorize creating a catalog of imaginary related SKUs. Use only supported full-look/component/detail views, intentionally repeated exact cutouts, or restrained empty/decorative slots as defined in `references/creative-template-lock.md`.

For `product-development-board`, create multiple representations of the same verified item rather than a styling outfit or a fake collection. Automatically choose binder spec sheet, retail line sheet or studio moodboard from the request and input. Preserve the main product exactly; sketches, swatches and close crops may simplify presentation but cannot introduce unsupported construction, colorways, matching pieces, prices or claims.

For `multi-template-batch`, use the catalog's registered template IDs and brand-safe copy. A single product remains the sole product source for the whole batch. Adapt slot counts to the product type: never split a one-piece into a fictional bikini, invent matching pieces, or present detail crops as separate SKUs. Every text-bearing output uses only `berlook`, `swimwear`, and, when a slogan is present, the exact line `berlook, be your look.`. Never reproduce ChatGPT, Apple Messages, weather-app or competitor UI branding from a screenshot reference.

## Model

### Reference Roles And Art Direction

Inspect both saved model lifestyle references before composing the prompt:
- Pose option 1: relaxed front view holding a straw hat beside the thigh, small jewelry and wind-touched hair; layered palms, coastal greenery, rocks and surf.
- Pose option 2: spontaneous smile, torso turn, lifted hat and bent leg; a lively vacation snapshot with the same believable coastal setting. Borrow movement and mood, not a rear view when the product's back is unknown.

The actual current product image is the sole garment source. Style references are not evidence of this product's hidden construction, face, hair color or body shape. Keep the existing blonde/blue-eyed adult model default unless the user changes it. Never reproduce screenshot borders, carousel dots, UI, another person's identity or reference swimsuit. When uploading, explicitly map the product attachment and both style attachments by role, rather than assuming attachment order.

Choose one coherent moment per image, not a checklist of simultaneous gestures. Default options include a small walking step with a softly bent knee and a hat carried beside the leg; weight shifted onto one leg with a slight torso turn while lightly touching a hat brim; or a relaxed front three-quarter pose with one arm lifting a hat and the other resting naturally. Let elbows, wrists, shoulders and expression stay easy. Keep balance and ground contact plausible. Avoid straight locked knees, symmetric arms glued to the body, mannequin stiffness, exaggerated back arch, forced contortion or sexualized framing. A rear/over-shoulder view needs actual back-product evidence; use a front-compatible action otherwise.

Automatically coordinate a straw sunhat (worn or held) with small earrings by default; a fine bracelet or a few subtle rings may be added when harmonious. Accessories are unbranded styling concepts, not claimed products. Keep hands and earrings anatomically attached, hat grip/shadow plausible, and straps, neckline, cutouts and ties readable. Do not pile on accessories or cover garment details with a bag, hair, hat or arm. Choose a simpler action if hand/hat interaction fails.

Use a real-looking inhabited natural coastline, not a flat sea-and-sand backdrop: visible coconut palms/palm fronds and/or coastal rock formations, optionally shrubs, textured sand and breaking surf. Choose a geographically and visually coherent scene, not every element at once. Foreground, model and background share perspective, light direction, color temperature and believable contact shadows. Keep meaningful coastal detail readable rather than hiding it in heavy blur. Late-afternoon coastal light is a good default; subtle on-camera fill is optional when it suits the references, without underexposing the background or clipping skin. Preserve natural imperfections, wind, water texture and irregular vegetation; avoid HDR halos, artificial teal/orange grading, pasted-in palms or a studio-cutout look.

```text
Use case: compositing
Asset type: photorealistic coastal lifestyle swimwear photograph for Instagram, portrait 4:5
Input images: [product attachment] is the sole swimsuit source, not an identity reference. [style attachments] guide relaxed movement, accessories, coastal environment and photographic mood only; do not copy their person, garment or UI.
Primary request: a candid-looking vacation photograph of a fictitious clearly adult female model aged 25-35 wearing the referenced swimsuit, with believable real-world fit and a relaxed natural action rather than a rigid straight standing pose.
Subject: European/Western fashion styling, blonde hair, naturally blue eyes, sun-kissed wheat-toned skin, natural adult proportions. Eye color comes from believable lighting, not artificial bright saturation. An unforced expression, gently wind-moved hair and natural facial asymmetry.
Product invariants: [all visible observed appearance and construction details]. Preserve print, seams, straps, coverage, neckline and hardware; fit naturally without redesigning.
Pose and action: [one selected front-compatible action with weight shift, softly bent limb(s), relaxed shoulders and plausible balance]. Clear swimsuit visibility, natural hands and feet; no locked symmetric mannequin stance.
Accessories: [coordinated straw hat worn or naturally held, small earrings; optional restrained jewelry]. Believable grip, placement, scale and contact shadows; do not obstruct garment details.
Scene: [specific coherent coastline with coconut palms/palm fronds and/or irregular coastal rocks, optional low coastal greenery], textured sand and recognizable surf. Not only sea and sand. Readable environmental detail with natural depth, subordinate to the garment but not erased by blur.
Framing: three-quarter or full-body view clearly showing the entire swimsuit; retain head, any raised hand/hat, and limbs essential to the chosen action. Allow space around the gesture within the 4:5 crop, with enough facial detail to look natural.
Materials and fit: fine skin pores, subtle freckles and tonal variation, natural highlights, real fabric weave/seams, plausible stretch and contact at garment edges. No waxy smoothing, plastic skin, over-sharpening, body reshaping or exaggerated wet/oiled effect.
Lighting and camera: [coherent natural coastal light; optional subtle fill]. Realistic skin color, consistent subject/background exposure, perspective, shadow direction and ground contact. Natural travel/editorial photography, not CGI, a studio composite, or excessive beauty retouching.
Constraints: correct limbs, hands and anatomy; no nudity or sexualized pose, text, fake logos, watermark, screenshot UI or recognizable real-person likeness. Do not infer unseen back construction or use style-reference construction to fill gaps.
```

### Visual Acceptance Checks

- Product: compare neckline, strap count, print, cutouts, ties, seams, coverage and hardware against the current product, not the style images. Cloth should contact the body plausibly without melted edges or invented construction.
- Movement: reject a rigid straight standing result. Look for a coherent action, relaxed joints, believable weight distribution, and natural expression; check fingers, bent limbs and any visible feet at close range.
- Accessories: hat and small earrings are present by default unless the user requests otherwise; check grip, finger count, attachment, scale and occlusion. Accessories must not hide essential product details.
- Environment: palms and/or coastal rocks/vegetation are recognizable beyond water and sand; perspective, wind, lighting, shadows and ground contact agree across person and scene. Reject visibly pasted-on vegetation, repeated rock textures or a floating subject.
- Photographic realism: inspect face/skin close crop and full frame. Retain pores and subtle tonal variation without fake noise, plastic skin, oversharpened eyes or excessively blurred scenery. Check final crop preserves the chosen gesture and essential product details.

Use front-facing or slight front three-quarter views for front-only product evidence. Ask for a back reference if a back view is specifically requested. If a check fails, target that defect in the next correction within the shared two-revision limit. Report unresolved discrepancies; label uncertain output a styling concept rather than an accurate catalog photograph. Realistic appearance is an artistic target, not proof of actual fit or an actual human photoshoot.
