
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

Start with [The Founder’s Journal Design Philosophy](DESIGN.md) for the visual
identity, reference pages, lessons from past releases and three-pass review.
The instructions below cover implementation and testing.

Essays live at `/essays/<slug>/`. The full Dawn manuscript lives in
`_readings/dawn.md`. Set `discussion_number` when moving a page with an
existing Giscus conversation.

The Jekyll source lives in `docs/`. Edit `_data/navigation.yml` for shared links and
`_data/projects.yml` for projects. The first three projects also appear on the homepage.
The newest published essay leads the homepage. Order the supporting essays by slug
in `_data/selections.yml`. Keep these presentation choices out of the topic lists.

Give each post one category and one or two tags from `docs/_data/topics.yml`.
Use the keys in front matter. The file supplies reader-facing labels for categories and
topics. The categories are Startups, Engineering and Reflections. The tags are
Company of One, AI Agents, Product Strategy, Open Source, Memory & Identity and Books.
Use Books for writing about the collection. Keep its reader discussion separate
from the Giscus thread for an individual essay.

The collection, search results and print offers use the records in `_data/books.yml`.
Use a catalog key in an essay’s `book` field. Keep chapter anchors stable. Use `book.home` for the landing page,
`book.read` for the reading destination and
`book.discussion` for the readers’ thread when available. The chapter list and
chapter links for 42 Degrees at Dawn share `docs/_data/dawn.yml`.

The header and footer share the original inline logo and Major Mono Display.
Self-hosted Latin fonts come from Fontsource. Their license files are in
`docs/assets/fonts/`.

Keep the social preview in `image`. For a title card that repeats the byline,
set `show_banner: false` and let the essay open with its first paragraph.
For a letter, `title_break: " — "` displays the subtitle on a second line while
keeping the original title in the feed, search results and social metadata.

Use `_includes/asset-url.html` for local CSS, JavaScript and the search index.
GitHub Pages supplies the commit revision. Local builds fall back to the build
time. Returning readers get a new URL when the site changes.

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
the approved categories and tags, search results, the Atom feed and the pairing
of Blurb store and preview links.

The optional browser checks use Python Playwright and Chromium. They test a local
build at five widths, cover search, chapter navigation and comments, and block
external traffic. Pass `--chromium` to use an existing Chromium executable. Omit
`--screenshots` for checks without captures.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/check_reading.py docs/_site --screenshots "$HOME/journal-review"
```

Run `make test` after installing the Ruby bundle in `docs` and Playwright
with Chromium. Use `make test CHROMIUM=/usr/bin/chromium` for a system browser.

Schedule essays for midnight in California with a dated filename and explicit
offset in front matter, e.g. `date: 2026-12-31 00:00:00 -0800`. Pages builds
from `main/docs`. Actions checks at 07:07 and 08:07 UTC for due posts since
the last successful Pages build. Runs can be delayed. To retry, run
**Publish scheduled essays** on main.

After adding or replacing artwork, run `python3 scripts/images.py` with
ImageMagick installed. Commit the generated dimensions and responsive WebP
files. GitHub Pages serves those variants directly.
