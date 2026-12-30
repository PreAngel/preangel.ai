
## Logo: The "Infinite Face" Monogram

This is a continuous line design that forms an abstract "PA" while also resembling a friendly, winking face or a pair of eyes.

Pros:

- Unique & Memorable: This is the most distinct and ownable design of the three. The face-like quality is unexpected and highly memorable.
- Person + AI Synergy: It brilliantly captures the "Person + AI" concept by blending a human element (the face) with a technical one (the continuous loop). It feels approachable and collaborative.
- Excellent Favicon: Its simple, contained shape and unique character make it an outstanding favicon that will stand out in a browser tab.

Cons:
- Playful Tone: The "face" interpretation gives it a slightly more playful and less "serious" corporate feel compared to the other two. This is a stylistic choice, not necessarily a negative.

This final logo brilliantly captures the essence of PreAngel.AI:

- The "Person + AI" Synergy: The continuous line elegantly fuses the letters 'P' and 'A' into a single, inseparable form, symbolizing the seamless partnership between the human founder and the AI co-founder system.
- Human & Approachable: The subtle face and winking expression give the brand a unique, friendly, and benevolent character—a true "Angel" in the often cold world of technology.
- Energetic & Distinctive Color: The "Cosmic Orange" is vibrant, creative, and confident. It stands out boldly against the sea of corporate blues common in the tech sector, signaling energy and new beginnings.
- Ultimate Versatility: As discussed, this high-contrast, minimalist shape is ideal for all applications. It will look stunning as a large header on your website and remains perfectly recognizable as a tiny 16x16 pixel favicon in a browser tab.

## Founder’s Journal

The Jekyll source lives in `docs/`. Edit `_data/navigation.yml` for shared links and
`_data/projects.yml` for projects. The first three projects also appear on the homepage.
The newest published essay leads the homepage. The remaining selections use the
`pinned` tag. The collection and print offers use the `book` data in the associated
posts. Keep the original reading URLs and use `book.home` for each book’s landing page.

The header and footer share the original inline logo and Major Mono Display.
Self-hosted Latin fonts come from Fontsource. Their license files are in
`docs/assets/fonts/`.

Run the link and publication checks from the repository root with Python 3.9+.

```sh
(cd docs && bundle exec jekyll build)
python3 tests/check_site.py
```

To review scheduled posts, build into a separate directory outside the site source.

```sh
preview=$(mktemp -d)
(cd docs && bundle exec jekyll build --future --destination "$preview")
python3 tests/check_site.py "$preview" --future
```

The checks expect a root deployment. They cover navigation, local links, anchors,
search results, the Atom feed and the pairing of Blurb store and preview links.
