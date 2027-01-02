# incredible-consulting.com: the community of independent consultants

**Domain:** incredible-consulting.com
**Role:** Community. Not a company, and not a consulting offer.
**Changed:** 1 January 2027, on Linda's decision. Before that it was the site of the consulting practice.

## What it is

A community of independent consultants that meets regularly.

- **Freelance consultants** are listed on `/consultants/`.
- **Consulting companies** are listed as partners on `/partners/`. The page is not in
  the main menu until the first partner is listed (see `hugo.toml`).
- **Meetups** are described on `/meetups/`, without dates.

On 1 January 2027 Linda decided that access is by invitation and that the pages show
no meetup dates. The site states that and
offers two ways to ask: an email to Linda or a short call. Do not write rules,
criteria, fees or an application process on the pages.

## Content map

```
content/
  _index.md                  Homepage, composed in layouts/home.html
  about/                     What it is, what it is not, questions
  meetups/                   No dates, by decision
  consultants/               One page per listed consultant
  partners/                  Companies come from data/partners.yaml
  join/                      Contact: email or a short call
  legal/                     Imprint (shared shortcode) and privacy (own text)
data/
  partners.yaml              Empty until there is a real entry
layouts/
  baseof.html                The theme's, plus analytics in the head
  list.html                  Section pages, with optional data listing
  partials/analytics.html    Plausible, production builds only
  shortcodes/privacy.html    Overrides the shared privacy notice
  shortcodes/imprint.html    The shared imprint without the closed EU platform
  shortcodes/contact.html    Email and short call buttons
```

## How to add an entry

- **Consultant:** add `content/consultants/<name>.md`, modelled on
  `linda-mohamed.md`, with at least one of `website`, `linkedin` or `email`,
  an optional `built` list with things the person has built (also shown on the
  homepage), an optional `offers` list with links to the person's own offers, and a 4:5 photograph in `assets/images/` if there is one.
- **Partner:** add an entry to `data/partners.yaml`. The format is described there.

Everything is maintained by hand; nothing is imported from the consultants' own
sites. When an offer changes or disappears there, change it here. Leave prices
out, they belong on the offer page.

Publish an entry only after the person or company has approved it in writing. No
placeholder people or companies.

## The former consulting pages

`services`, `engagements`, `industries`, `case-studies`, `method`, `platforms`,
`team`, `pricing`, `faq` and `contact` are still in `content/`, and are excluded
from the build in `hugo.toml` under `[module]`. Their old addresses redirect to
the new pages through `aliases`. `layouts/team/` moved to `layouts/consultants/`.
The data files `process`, `engagements`, `case-studies`, `results`, `comparison`, `guilds`,
`roster` and `testimonials` belong to those pages and are not used now.

## Analytics and privacy

Plausible, without cookies, set in `hugo.toml` as `plausible_src`. If the
analytics or the way people get in touch changes, change
`layouts/shortcodes/privacy.html` first. The shared notice in the theme still
says "no analytics", which is not true for this site or incredible-consulting.org.

## Images

### 1. The mood library, shared

`themes/incredible/assets/img/mood/` holds 26 text-free brand images, near-black
with one brass light source. They live in the theme so every site in the family
draws on the same set, and they are documented image by image, with the subject
position of each, in
[the library README](themes/incredible/assets/img/mood/README.md).

Every page except the profiles sets one as its hero:

```
image: "img/mood/prism.webp"
```

**The composition rule that governs the choice:** the hero scrim is opaque on the
left, because the headline sits there. A hero image must put its subject on the
right or in the centre. `tools.jpg` is the one image in the set with a left-hand
subject; it is for figures, never for a hero.

### 2. The founder photographs

`assets/images/` holds four real photographs of a real person.

| File | Ratio | Used by |
|---|---|---|
| `linda-mohamed-portrait.jpg` | 4:5 | `/consultants/linda-mohamed/` portrait slot |
| `linda-mohamed-stage-cnda-2026.jpg` | 4:5 portrait | Homepage founder band. Cloud Native Days Austria 2026, photo by Gisiphotography (Gisi Taschner, Carl Hohenbalken), from the Cloud Native Days Austria website |
| `linda-mohamed-vienna.jpg` | 16:9 | Her social card on the profile page. Was the homepage founder band until 14 November 2026. Also on `/about/`. Photo by Dmytro Hlotenko |
| `linda-mohamed-community-day.jpg` | 3:2 | `/consultants/linda-mohamed/` documentary figure. Photo by Dmytro Hlotenko |

Provenance: frames from the founder's own 2026 intro deck, colour graded to sit
on the near-black canvas and not otherwise altered. Do not replace these with
generated faces. The mood and statement libraries are rendered brand imagery, not
photographs of real places or people; their source is the Engineering Mastery
deck series of September 2026.

`assets/images/statements/` holds images with wording from the consulting
practice. Do not use them on this site.

## Conventions

- No em-dashes and no emojis, anywhere.
- Plain, short sentences. No marketing words.
- No client names without written permission.

## Local development

```
make dev      # hugo server with drafts, first free port from 1313
make build    # hugo --gc --minify --panicOnWarning
make check    # strict build to a temp dir, prints OK or FAIL
make clean    # remove public, resources/_gen, .hugo_build.lock
```

The theme is a git submodule. After cloning:

```
git submodule update --init --recursive
```
