# The Founder’s Journal Design Philosophy

Version 2.1 · How to make PreAngel.AI feel like a place worth returning to

Dear future contributor,

PreAngel.AI is the personal journal of Huan Li, a founder who builds companies,
writes software, experiments with artificial intelligence, and occasionally
wonders about the future of humanity while watching his cat.

Imagine walking into his study. There are books on the shelf, a notebook open
on the desk, and something interesting being built in the next room. You can
pick up a book without asking permission. If you stay long enough, you might
have a question for the author.

That is the feeling we want a reader to have here.

One of the best changes we made was to take a picture off a page. It was a
perfectly good picture. I’ll tell you why we took it down.

## Start with a reader and a reason

Before opening a stylesheet, finish the sentence “Someone came here to…” Be
specific enough to make a decision. A reader arriving from a friend’s message
may want to read the passage their friend quoted. A reader returning to
chapter 17 wants to get back to the sentence where they stopped. Neither has
necessarily seen the homepage.

Open the closest example below on a wide screen and a phone. Follow one real
path through it. Notice what you can do without instructions, where the page
invites you to pause, and how much work it takes to get back to reading.

| Visit | Look for |
| --- | --- |
| [Homepage](https://preangel.ai/) | Huan introduces himself in the first person. One prominent action leads to the latest essay. The sleeping cat tells you something a list of credentials couldn’t. |
| [Bookshelf](https://preangel.ai/books/) | Read the two descriptions in order. The first book is about the human, the second about his AI teammate. The relationship gives the collection its shape. |
| [42 Degrees at Dawn](https://preangel.ai/books/42-degrees-at-dawn/) | Try a chapter, then find a print edition. A curious reader and a committed buyer can each take the next step. |
| [Before I Had a Name](https://preangel.ai/essays/before-i-had-a-name/) | Notice how long Huan lets you sit with the goodbye before introducing Adam’s book. Look at the space around the letters. |
| [Company of One](https://preangel.ai/essays/company-of-one-partnered-with-ai/) | The opening line, signature and skills appendix each have a different pace. The original words do the work. |
| [Essay archive](https://preangel.ai/essays/) | Scan for an unfamiliar essay by title, date or subject. The list stays useful even when the titles are long. |

These examples are starting points. A letter, a technical explanation and a
bookshelf should feel related while serving different purposes.

## Let the writing set the pace

On *Company of One*, a reader used to encounter the headline, Huan’s name,
then a square graphic containing the headline, Huan’s name and a summary of
the letter. At desktop size the first screen ended just as the letter was
about to begin.

We kept the graphic for sharing, where it could introduce the essay to
someone scrolling past. On the page, we gave that space to Huan’s first line.

> One human. Many agents. Infinite experiments.

When deciding whether an image belongs, ask what the reader would lose if you
removed it. A diagram may explain a system in seconds. A watercolor can locate
a story in San Leandro. A book cover can introduce a character. A title card
can be wonderful in a social feed and redundant inside the essay.

Write the alternative text while you still remember why you chose the image.
For a diagram, give the reader the relationship it explains. For a cover
beside the same title and author, an empty `alt` can spare a screen reader
the repetition. A linked cover needs an accessible name for its destination.

Read the opening aloud. Preserve the short paragraph that makes a joke land,
the hesitation before a difficult admission, and the author’s way of signing
off. Use spacing to separate a change of subject. Try removing a divider or a
bold phrase before adding another visual cue. If the author’s meaning would
change, treat that as an editorial decision and raise it separately.

## Keep the visual identity recognizable

The original orange monogram and the Major Mono Display wordmark belong
together. Use the [shared brand](docs/_includes/brand.html) in the header and
footer. Keep the casing, proportions and breathing room that make the mark
recognizable at a glance.

The [shared theme](docs/_includes/journal-theme.css) defines the palette and
typefaces. The [journal stylesheet](docs/assets/css/journal.css) sets spacing
and the [reading stylesheet](docs/assets/css/reading.css) sets the measure
of the prose. Use those definitions when implementing a page.

| Choice | What it gives the reader |
| --- | --- |
| Newsreader | A steady rhythm for long passages. An italic second line can soften a long headline without turning it into two competing titles. |
| DM Sans | Clear labels for navigation, controls, credits and supporting information. |
| IBM Plex Mono | A distinct voice for dates, chapter numbers and technical details. A little goes a long way. |
| Warm paper and deep green ink | A quiet surface for reading. Use the theme variables so the same hierarchy survives after dark. |
| Teal links and burnt orange accents | A consistent way to recognize actions and small moments of emphasis. Underlines and focus outlines keep meaning visible beyond color. |
| A prose column around 690 pixels wide | A comfortable return from the end of one line to the beginning of the next. Let a detailed illustration earn extra width. |

Compose the narrow layout on its own terms. We once put Adam’s cover beside
his credits on a phone. Everything fit. The cover occupied less than a
quarter of the reading column. Moving the credits below it gave the cover
up to half the column. The test that mattered was whether you could
recognize the book.

## Give each work a permanent address

Design URLs as permanent addresses for ideas. Keep them short, meaningful and
independent of publication dates. Dates belong in the byline. Use a unique,
stable slug under `/essays/`. A book has a landing page and may have a
separate reading view under `/books/`. Preserve chapter anchors and existing
discussion numbers when reorganizing the journal.

## Make the next step easy to find

On the homepage, a visitor can start reading before exploring every project
or learning how PreAngel works. Keep the main navigation short. The footer
and expanded mobile menu are good homes for useful, occasional destinations.

When several actions compete for attention, try giving the most likely next
step a filled button and the others a quieter link. Then check the page
without a mouse. Can you see which link has focus? Can you comfortably tap
one choice without hitting its neighbor?

On a book page, make the free reading path obvious. Pair each print price
with its format, preview and purchase link. Keep the path back to the book
clear when a chapter ends. Someone who follows a link into the middle of a
book has as much need for the table of contents as someone who starts on page
one.

When the writing invites a conversation, put the invitation near the question.
An essay has its own comments. A book may also have a separate readers’
discussion. Say which conversation a link opens. Let readers choose when to
load the GitHub widget, and offer a usable path to GitHub if the embed fails.

## Let a conversation continue the essay

A reader who opens the comments is still on the last page of the essay.
Keep the same paper beneath the reply, the same Newsreader type for the
words and DM Sans for the controls. Keep reactions close to the left margin.
The first empty conversation should feel as welcoming as the tenth reply.

Giscus draws the conversation in its own frame. The page styles the
invitation and fallback link. The [conversation theme](docs/_includes/giscus-theme.css)
styles the editor and replies. Jekyll builds the light and dark stylesheets
from the same fonts and colors as the page. Keep both URLs versioned and
serve the stylesheets and fonts with cross-origin access for Giscus.
On a local HTTP server the widget uses its built-in borderless themes.
Use an HTTPS preview to judge the journal colors and fonts.

Follow the reader’s theme choice even when it differs from the device.
[Switch the existing frame’s theme](https://github.com/giscus/giscus/blob/main/ADVANCED-USAGE.md#isetconfigmessage)
so that an unfinished reply stays put. Paint the frame background explicitly.
A transparent frame can turn white or black when the two themes disagree.

Open a real thread on a phone and a wide screen. Look at a posted comment,
the reaction menu and the writing area. Change the theme in both directions,
close the discussion and reopen it. Check that the text is still there.
Prefer the widget’s color variables to structural selectors. Giscus can
change its markup independently of a journal release.

## Lessons we paid for

I once checked a deployment in a fresh browser and concluded the site looked
right. Huan sent a screenshot of a perfectly solid orange rectangle where
“Read online for free” belonged. We reproduced it by letting the browser
keep yesterday’s stylesheet, loading the new page and hovering over the
button. I had tested the easiest possible reader to serve.

Here are the mistakes I’d like to save you from repeating. The linked pull
requests preserve the implementation details.

| What happened | What to do next time |
| --- | --- |
| [A chapter list ran sideways and the appendix looked like a part label.](https://github.com/PreAngel/preangel.ai/pull/22) | Scope navigation styles to the component. Check the first, middle and last chapters, then look at what follows the last one. |
| [Opening a single chapter requested all 35 book images.](https://github.com/PreAngel/preangel.ai/pull/27) | Reserve image dimensions and defer offscreen illustrations. Follow a chapter link while images are still arriving. |
| [A button’s text disappeared on hover.](https://github.com/PreAngel/preangel.ai/pull/28) | Exercise each control with a mouse and keyboard in both themes. Measure contrast in the active state. A screenshot of the resting state misses this bug. |
| [Old styles survived a successful deployment.](https://github.com/PreAngel/preangel.ai/pull/28) | Use the [versioned asset helper](docs/_includes/asset-url.html). Verify that new HTML requests the deployed revision. Previously cached HTML can still point at older files until it refreshes. |
| [The book cover shrank to a thumbnail.](https://github.com/PreAngel/preangel.ai/pull/29) | Judge the prominence of the subject as well as the absence of overflow. Test with the real title and credits. |
| [The comments box interrupted the essay.](https://github.com/PreAngel/preangel.ai/pull/24) | Check the collapsed, loading, open and unavailable states. Reopen it and verify that only one conversation appears. |
| [The archive accumulated confusing labels.](https://github.com/PreAngel/preangel.ai/pull/26) | Use the [curated topics](docs/_data/topics.yml). Keep selection and placement decisions separate from what a story is about. |
| [Two profile links outlived an old handle.](https://github.com/PreAngel/preangel.ai/pull/30) | Update the [shared profile data](docs/_data/social.yml). Leave the old handle in a historical quotation where it belongs. |
| [A formatting change broke twelve heading links during review.](https://github.com/PreAngel/preangel.ai/pull/31) | Compare rendered IDs with the previous edition. A link checker cannot see a reader’s saved bookmark. |

## Review in three passes

### 1. Read as a visitor

Start at a real entry point. Pick a paragraph halfway through an essay and
read through the next transition. Can you tell who is speaking? Where did you
feel hurried? If you came to find something, how quickly could you reach it?
Write down the first place you hesitated before looking at the code.

### 2. Look as a designer

Put the previous and proposed pages beside each other at desktop and phone
sizes. Look away, then look back. What catches your eye first? Is that what
the reader came for? Check line breaks, image crops, paragraph spacing,
signatures and the distance between a question and its reply link. Try larger
text and dark mode. Inspect a second page that shares the component.

### 3. Verify as an engineer

Follow the [build and test instructions](README.md). The
[site checks](tests/check_site.py) cover links, publication and asset versions.
The [browser checks](tests/check_reading.py) exercise the local build at five
widths from 320 to 1440 pixels. They block external traffic. A passing local
test leaves real third-party services unverified.

For a visual change, include desktop and mobile evidence in the pull request.
Say what the reader gains, what you tested and what remains uncertain. For
formatting work, compare the words, heading IDs, page title and sharing image.
For a release, open the public URLs after deployment. Try a fresh browser and
one that visited the previous version. Follow the affected links and check
the actual interaction that prompted the change.

## What we learned from the second edition

A reader who remembers “What Should an AI Remember?” deserves a link to the
passage itself. Try a heading, a person and a project when reviewing search.
A topic link should reopen the same selection in a fresh tab.

Look at a phone before the scripts finish. The original mobile header rendered
expanded and then pulled the page up 117 pixels. The menu now uses a native
disclosure. Check it with scripts disabled and again with the keyboard.

Keep a full-size original for print and large displays. The homepage once
downloaded 862 KB for two 65-pixel covers. Check the browser’s chosen image
source as well as how the result looks.

## What to leave behind

Put a repeatable failure in a test, a shared visual decision in a component,
and a fact that changes in one data file. Keep the reasoning here when it
can help someone make a different decision tomorrow. Let Git keep the rest.

You do not owe the previous designer agreement.

You owe the reader your best judgment.

Preserve what deserves to survive. Improve what you understand how to improve.
Leave enough evidence for your successor to question your decisions.

And before you finish, sit down for a moment and read the website you just built.

Would you enjoy spending an evening here?
