# Tarot Card Art Direction

## Goal

Create a complete 78-card tarot deck plus one card back for a livestream HTML mini app. The art should feel clear on camera, readable in OBS, and consistent enough to work as one deck.

## Visual Style

- Style: warm fantasy cartoon illustration with clean silhouettes, soft painterly shading, and crisp symbolic details.
- Mood: mysterious, theatrical, friendly for livestream use; avoid horror, gore, or heavy darkness.
- Audience: casual livestream viewers who need to understand the card image quickly.
- Composition: centered subject, vertical tarot-card framing, generous safe margins for an added title band.
- Border: consistent ornate tarot border, thin gold linework with dark jewel-toned accents.
- Text in generated image: no text, no letters, no numbers. Card names will be overlaid later in HTML or batch processing.
- Finish: polished game-card illustration, not sketchy, not photorealistic.

## Format

- Final card ratio: 4:7 vertical tarot ratio.
- Recommended source size: 1024x1792.
- App display size: scale down to fit HTML/OBS.
- Source format: PNG or high-quality WebP.
- Runtime format: WebP for faster app loading.
- Filename style: lowercase English slugs, stable IDs.

## Palette

- Global palette: midnight blue, deep teal, warm gold, soft ivory, muted rose, and controlled violet accents.
- Major Arcana: more luminous and symbolic.
- Wands: warm amber, red, sunlit greens.
- Cups: blue, turquoise, rose, moonlit water.
- Swords: cool sky blue, silver, pale gray, sharp light.
- Pentacles: green, earth, gold, harvest tones.

Avoid making the whole deck a single purple/blue gradient style. Each suit should have a recognizable accent while keeping the shared border and lighting language.

## Shared Prompt Template

```text
Use case: illustration-story
Asset type: tarot deck card art for a livestream HTML mini app
Primary request: create the tarot card image for "<CARD_NAME>".
Scene/backdrop: symbolic fantasy tarot scene matching the traditional meaning of the card, simplified for quick readability on a livestream.
Subject: <CARD_SPECIFIC_SUBJECT>
Style/medium: warm fantasy cartoon illustration, polished game-card art, clean silhouettes, soft painterly shading, crisp symbolic details.
Composition/framing: vertical 4:7 tarot card composition, centered subject, ornate consistent thin gold tarot border, safe empty lower title band area, no cropped important details.
Lighting/mood: magical soft light, clear focal point, mysterious but friendly.
Color palette: midnight blue, deep teal, warm gold, soft ivory, plus suit-specific accent colors.
Text: no text, no letters, no numbers, no watermark.
Constraints: consistent deck style, readable at small size, no photorealism, no horror, no gore, no copyrighted tarot deck imitation.
Avoid: misspelled text, random symbols, cluttered background, extra border styles, realistic photo look.
```

## Sample Prompt Set

### major_00_fool

```text
Use case: illustration-story
Asset type: tarot deck card art for a livestream HTML mini app
Primary request: create the tarot card image for "The Fool".
Scene/backdrop: a young cheerful traveler stepping toward a bright cliff path at dawn, open sky, distant mountains, a small white companion animal shape beside them, light travel bundle, sense of new beginning.
Subject: playful traveler in colorful cloak, one foot forward, carefree expression, symbolic sunlit path.
Style/medium: warm fantasy cartoon illustration, polished game-card art, clean silhouettes, soft painterly shading, crisp symbolic details.
Composition/framing: vertical 4:7 tarot card composition, centered subject, ornate consistent thin gold tarot border, safe empty lower title band area, no cropped important details.
Lighting/mood: golden dawn light, optimistic, magical, clear focal point.
Color palette: sky blue, warm gold, soft ivory, fresh green, gentle rose accents.
Text: no text, no letters, no numbers, no watermark.
Constraints: consistent deck style, readable at small size, no photorealism, no horror, no gore, no copyrighted tarot deck imitation.
Avoid: misspelled text, random symbols, cluttered background, extra border styles, realistic photo look.
```

### major_02_high_priestess

```text
Use case: illustration-story
Asset type: tarot deck card art for a livestream HTML mini app
Primary request: create the tarot card image for "The High Priestess".
Scene/backdrop: a calm mystical priestess seated between two symbolic pillars before a moonlit veil, crescent moon motif, quiet water and stars behind her.
Subject: serene priestess with luminous robe, closed book or scroll held gently, intuitive and composed expression.
Style/medium: warm fantasy cartoon illustration, polished game-card art, clean silhouettes, soft painterly shading, crisp symbolic details.
Composition/framing: vertical 4:7 tarot card composition, centered subject, ornate consistent thin gold tarot border, safe empty lower title band area, no cropped important details.
Lighting/mood: moonlit blue glow, secretive, wise, peaceful.
Color palette: deep blue, silver, ivory, teal, subtle violet accents.
Text: no text, no letters, no numbers, no watermark.
Constraints: consistent deck style, readable at small size, no photorealism, no horror, no gore, no copyrighted tarot deck imitation.
Avoid: misspelled text, random symbols, cluttered background, extra border styles, realistic photo look.
```

### major_06_lovers

```text
Use case: illustration-story
Asset type: tarot deck card art for a livestream HTML mini app
Primary request: create the tarot card image for "The Lovers".
Scene/backdrop: two kind figures standing face to face in a bright garden, warm sunlight, gentle angelic light shape above, symbolic choice path splitting behind them.
Subject: balanced pair of characters with respectful body language, emotional connection, harmony and choice.
Style/medium: warm fantasy cartoon illustration, polished game-card art, clean silhouettes, soft painterly shading, crisp symbolic details.
Composition/framing: vertical 4:7 tarot card composition, centered subject, ornate consistent thin gold tarot border, safe empty lower title band area, no cropped important details.
Lighting/mood: warm golden light, romantic but tasteful, hopeful.
Color palette: warm gold, rose, green, ivory, soft sky blue.
Text: no text, no letters, no numbers, no watermark.
Constraints: consistent deck style, readable at small size, no photorealism, no nudity, no horror, no gore, no copyrighted tarot deck imitation.
Avoid: misspelled text, random symbols, cluttered background, extra border styles, realistic photo look.
```

### major_13_death

```text
Use case: illustration-story
Asset type: tarot deck card art for a livestream HTML mini app
Primary request: create the tarot card image for "Death".
Scene/backdrop: symbolic transformation scene with a calm armored rider passing through a twilight field, white flower banner, sunrise beginning beyond distant hills.
Subject: non-gory skeletal or masked transformation rider, dignified and symbolic, emphasizing ending and renewal rather than fear.
Style/medium: warm fantasy cartoon illustration, polished game-card art, clean silhouettes, soft painterly shading, crisp symbolic details.
Composition/framing: vertical 4:7 tarot card composition, centered subject, ornate consistent thin gold tarot border, safe empty lower title band area, no cropped important details.
Lighting/mood: twilight with hopeful sunrise, solemn, transformative, not scary.
Color palette: deep teal, muted black, ivory, warm sunrise gold, pale rose.
Text: no text, no letters, no numbers, no watermark.
Constraints: consistent deck style, readable at small size, no photorealism, no gore, no horror shock, no copyrighted tarot deck imitation.
Avoid: blood, violence, frightening close-up skull, misspelled text, random symbols, cluttered background, extra border styles, realistic photo look.
```

### major_17_star

```text
Use case: illustration-story
Asset type: tarot deck card art for a livestream HTML mini app
Primary request: create the tarot card image for "The Star".
Scene/backdrop: a gentle figure by a clear pool under a large radiant star and smaller stars, pouring glowing water into the pool and onto the earth, calm night landscape.
Subject: peaceful hopeful figure with flowing robe, luminous water, open sky, symbol of healing and renewal.
Style/medium: warm fantasy cartoon illustration, polished game-card art, clean silhouettes, soft painterly shading, crisp symbolic details.
Composition/framing: vertical 4:7 tarot card composition, centered subject, ornate consistent thin gold tarot border, safe empty lower title band area, no cropped important details.
Lighting/mood: clear starlight, hopeful, healing, magical.
Color palette: midnight blue, turquoise, silver, ivory, soft gold.
Text: no text, no letters, no numbers, no watermark.
Constraints: consistent deck style, readable at small size, no photorealism, no nudity, no horror, no gore, no copyrighted tarot deck imitation.
Avoid: misspelled text, random symbols, cluttered background, extra border styles, realistic photo look.
```

### card_back

```text
Use case: stylized-concept
Asset type: tarot deck card back for a livestream HTML mini app
Primary request: create a unified tarot card back design.
Scene/backdrop: symmetrical ornate mystical card back with moon, star, sun, and subtle eye motifs arranged as decorative symbols, no front-facing character.
Subject: elegant centered mandala-like tarot back pattern, readable at small size.
Style/medium: warm fantasy cartoon ornament design, polished game-card art, clean linework, soft shading.
Composition/framing: vertical 4:7 tarot card composition, perfect symmetry, ornate thin gold tarot border, centered emblem, generous margin.
Lighting/mood: mystical, premium, calm.
Color palette: midnight blue, deep teal, warm gold, ivory highlights, restrained violet accents.
Text: no text, no letters, no numbers, no watermark.
Constraints: must look like a card back, not a card front; consistent border with the deck; no copyrighted tarot deck imitation.
Avoid: words, initials, logos, clutter, photorealism, random symbols.
```

## Naming

- `major_00_fool.webp`
- `major_01_magician.webp`
- `major_02_high_priestess.webp`
- `major_03_empress.webp`
- `major_04_emperor.webp`
- `major_05_hierophant.webp`
- `major_06_lovers.webp`
- `major_07_chariot.webp`
- `major_08_strength.webp`
- `major_09_hermit.webp`
- `major_10_wheel_of_fortune.webp`
- `major_11_justice.webp`
- `major_12_hanged_man.webp`
- `major_13_death.webp`
- `major_14_temperance.webp`
- `major_15_devil.webp`
- `major_16_tower.webp`
- `major_17_star.webp`
- `major_18_moon.webp`
- `major_19_sun.webp`
- `major_20_judgement.webp`
- `major_21_world.webp`
- `wands_01_ace.webp` through `wands_14_king.webp`
- `cups_01_ace.webp` through `cups_14_king.webp`
- `swords_01_ace.webp` through `swords_14_king.webp`
- `pentacles_01_ace.webp` through `pentacles_14_king.webp`
- `card-back.webp`

## Production Notes

- Generate and review a small style sample before producing the whole deck.
- Do not rely on generated text inside images.
- Keep every final asset in `塔罗牌/assets/tarot/cards/final/`.
- Keep style tests and rejected drafts in `塔罗牌/assets/tarot/cards/samples/`.
- Later, add card names and localized Chinese labels in the HTML app layer.
