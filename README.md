# PreAngel.AI

[Founder’s Journal](https://preangel.ai/) is Huan Li’s collection of essays,
books and experiments with AI teammates. GitHub Pages builds `main/docs`.

Start with [DESIGN.md](DESIGN.md) for the visual philosophy and lessons from
past releases. [AGENTS.md](AGENTS.md) is the short guide for coding agents.

## Run the journal

Use Ruby 3.3 with Bundler, Python 3.12 and Chromium. The Jekyll, Markdown and
sitemap versions are in [docs/Gemfile](docs/Gemfile).

```sh
(cd docs && bundle install)
python3 -m pip install playwright==1.56.0
python3 -m playwright install chromium
make serve
```

Open <http://localhost:4000/>. Run `make build` for a static build or
`make test` for the complete check. With a system browser, use
`make test CHROMIUM=/usr/bin/chromium` instead.

## Publish an essay

Write one Markdown file in [docs/_posts](docs/_posts) named
`YYYY-MM-DD-short-unique-slug.md`. The slug becomes `/essays/short-unique-slug/`.
Keep it stable when revising a headline. Give the essay one category and one
or two tags using [topic keys](docs/_data/topics.yml).

```yaml
---
title: A title in the author’s voice
date: 2027-07-01 00:00:00 -0700
author: huan
category: reflections
tags: [memory-and-identity]
excerpt: A short invitation to read.
image: /assets/journal/desk.webp
---
```

Use `show_banner: false` for a social card that repeats the headline. Set
`title_break: " — "` to give a subtitle its own line. Add `book: adam` or
`book: dawn` when referencing that volume’s catalog data.

The latest published essay leads the homepage. Order the **Start here** list
by slug in [selections.yml](docs/_data/selections.yml). Scheduled entries stay
hidden until release. The archive lists every published essay so shared
filters such as [AI Agents](https://preangel.ai/essays/?topic=ai-agents) apply
across the whole journal.

### Scheduling

Schedule for midnight in California. Give the full timestamp and the correct
UTC offset, `-0800` in winter or `-0700` in summer. The [publishing workflow](.github/workflows/publish.yml)
checks at 07:07 and 08:07 UTC. It uses the last successful Pages build start
time to catch up on missed releases. GitHub can delay scheduled runs.

When a post is due the workflow asks the Pages API for a rebuild. It needs
Pages write access and runs only on main. Keep branch-based Pages publishing
enabled. For an authorized retry, run **Publish scheduled essays** on main.
After a release, check the homepage, Essays, search, Atom feed and sitemap
on the live domain.

Preview scheduled posts outside the public site directory.

```sh
preview=$(mktemp -d)
(cd docs && bundle exec jekyll build --future --destination "$preview")
python3 tests/check_site.py "$preview" --future
```

## Content map

| To change | Edit |
| --- | --- |
| Shared navigation | [navigation.yml](docs/_data/navigation.yml) |
| Projects and related stories | [projects.yml](docs/_data/projects.yml) |
| Author identity and biography | [people](docs/_people), using the filename stem as the author key |
| Public X handles | [social.yml](docs/_data/social.yml) |
| Covers, print prices, download and reading links | [books.yml](docs/_data/books.yml) |
| Dawn reading text | [dawn.md](docs/_readings/dawn.md) |
| Chapter links and featured samples | [dawn.yml](docs/_data/dawn.yml) |

The bookshelf and search index iterate over the catalog. A local manuscript
lives in `_readings` and has its own address under `/books/`. Keep chapter
IDs stable. Adam’s official book homepage remains on Wechaty. His book text
is [#3738](https://github.com/wechaty/wechaty/discussions/3738) and the readers’
discussion is [#3740](https://github.com/wechaty/wechaty/discussions/3740).

New essay comments use Giscus pathname mapping. Before moving a page with an
existing thread, record its GitHub `discussion_number` in front matter.
[Historical feed IDs](docs/_data/feed_ids.yml) let existing Atom subscribers
recognize the same essays after the address change. New entries use their
permanent URL.

## Images and verification

Place originals in `docs/assets`. For new or replaced artwork, run
`python3 scripts/images.py` with ImageMagick installed. Commit the generated
dimensions and WebP variants. Use [image.html](docs/_includes/image.html)
for responsive slots. Self-hosted fonts and their licenses are in
[docs/assets/fonts](docs/assets/fonts). Use [asset-url.html](docs/_includes/asset-url.html)
for versioned CSS, JavaScript and search data.

[Journal checks](.github/workflows/check.yml) builds the current and scheduled
editions. The site checks cover internal links, search destinations, metadata,
feed authors, book offers and the sitemap. Chromium tests exercise keyboard
navigation, comments, chapter links, filters and responsive layouts. External
services are blocked in those tests. Capture local screenshots with
`python3 tests/check_reading.py docs/_site --screenshots /path/to/review`.
