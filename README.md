# manchanda.co.uk

Personal site of Ganga Singh Manchanda, built with Jekyll and served by GitHub Pages.

## Structure

| Page     | Source          | URL          |
| -------- | --------------- | ------------ |
| About me | `index.html`    | `/`          |
| Research | `research.html` | `/research/` |
| MoSP     | `mosp.html`     | `/mosp/`     |
| Other    | `other.html`    | `/other/`    |
| Articles | `_posts/`       | `/mosp/<title>/` |

Navigation lives in `_data/nav.yml`; the current page is marked with Dirac
notation (`|research⟩`), and each top-level page takes its browser-tab title
from its nav label. Identity, the contact addresses and link row on the
about page, and the MoSP blurb and summary are all in `_config.yml`. Each
contact has an obfuscated `address` for display and a real `mailto`, so the
address shown is not the one in the link. Teaching goes in
`_data/teaching.yml`, talks and posters in `_data/presentations.yml`, and non-academic activities in
`_data/other.yml` — each section shows a placeholder pointing at its file while
that file is empty.

The whole design is one plain stylesheet, `assets/css/main.css` — there is no
Sass build step. The Leviathan plum carries the masthead on every page and the
whole MoSP panel; gold is reserved for what sits on the plum, for rules, and
for the bibliography numbering.

## Domain: www.manchanda.co.uk

The site is served by GitHub Pages at <https://www.manchanda.co.uk>. Only the
`www` name points at GitHub; everything else on the domain, mail included,
stays on Hosting UK.

- `CNAME` holds `www.manchanda.co.uk`, and `_config.yml` has the matching `url`
  with an empty `baseurl`.
- DNS is edited in Hosting UK's cPanel (Zone Editor). The one record that
  matters for the site is `www` -> CNAME -> `gangasm.github.io`.
- The bare domain `manchanda.co.uk` still resolves to Hosting UK, where a
  cPanel redirect (Domains -> Redirects, 301, wild card) forwards it to
  `https://www.manchanda.co.uk`. That redirect lives in the hosting account,
  not in this repo.
- Mail is delivered to the bare domain (`MX 0 manchanda.co.uk`). Do not point
  the apex `A` record at GitHub without first giving mail its own hostname, or
  mail to the domain will bounce.

Check it:

```sh
dig +short www.manchanda.co.uk      # gangasm.github.io, then GitHub's IPs
dig +short MX manchanda.co.uk       # 0 manchanda.co.uk.
curl -sI https://manchanda.co.uk    # 301 to https://www.manchanda.co.uk/
```

## Writing a post

Add a file to `_posts/` named `YYYY-MM-DD-slug.md`:

```yaml
---
title: But what IS a black hole?
subtitle: An optional one-line standfirst
venue: Submission to SoME 2025      # optional, shown beside the date
slides: /assets/slides/some.pdf     # optional, adds a "slides" link
author: Ganga Singh Manchanda
category: physics
---
```

`layout: post` is applied automatically. Work in progress goes in `_drafts/`,
which is excluded from the build; `jekyll serve --drafts` renders it locally.

MathJax loads on article pages automatically — write `$inline$` and `$$display$$`.

Put slide decks in `assets/slides/`.

## Images

`assets/images/portrait.jpg` is a square 1000px crop, pointed at by `portrait:` in
`_config.yml`; remove that key and the about page falls back to a placeholder.

The MoSP mark (`assets/images/mosp-mark.png`), the link-preview image
(`assets/images/og-image.png`) and the icons (`favicon.png`,
`assets/images/icon-180.png`, `icon-512.png`) are drawn by `_tools/seal.py`:
"MoSP" in Familjen Grotesk SemiBold with the o drawn as a solid gold disc for
the mark, and a gold ring around the same **M** for the icons. The script takes
`--gold` and `--plum` from `assets/css/main.css`, so rerun it if either token
changes. It needs Pillow and the variable TTF of Familjen Grotesk, from
[Google Fonts](https://fonts.google.com/specimen/Familjen+Grotesk)
(`FamiljenGrotesk[wght].ttf` in the download):

```sh
python3 _tools/seal.py "path/to/FamiljenGrotesk[wght].ttf"
```

## Running it locally

Requires Ruby 3.1 or newer — macOS's built-in Ruby 2.6 is too old, so install a
current one first (`brew install ruby`, then put it on your `PATH`).

```sh
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000/>.

Pushing to `main` is enough to publish; GitHub Pages builds the site itself.
