# manchanda.co.uk

Personal site of Ganga Singh Manchanda, built with Jekyll and served by GitHub
Pages at <https://www.manchanda.co.uk>. Pushing to `main` publishes it.

## Where things live

The rule: **what a page says** is in `_data/`, **how it looks** is in
`assets/css/main.css`, and **how it is laid out** is in the page's `.html` file.

| To change…                                   | Edit                         |
| -------------------------------------------- | ---------------------------- |
| The about page: bio, emails, links, portrait | `_data/about.yml`            |
| The research page: papers, positions, teaching, talks, education, awards | `_data/research.yml` |
| The MoSP page's title, blurb and introduction | `_data/mosp.yml`            |
| An article, or add a new one                 | `_posts/`                    |
| The menu                                     | `_data/nav.yml`              |
| Your name, the line under it, the site description | `_config.yml`          |
| Colours, fonts, spacing                      | `assets/css/main.css`        |
| The CV                                       | replace `assets/CV.pdf`      |

Each data file starts with a comment explaining its fields.

```
_config.yml           site-wide settings
_data/                the words on each page, one file per page
index.html            about page      /            (shape only)
research.html         research page   /research/   (shape only)
mosp.html             article list    /mosp/       (shape only)
_posts/               articles        /mosp/<title>/
_drafts/              unpublished articles
_layouts/             default.html wraps every page; post.html wraps an article
_includes/            nav.html, footer.html, and records.html (one dated list)
assets/
  css/main.css        the whole design, one plain stylesheet
  fonts/              Familjen Grotesk, self-hosted
  images/             portrait, MoSP mark, link preview, icons
  posts/<article>/    figures for an article
  theses/             thesis PDFs
  CV.pdf
feed.xml              RSS feed of the articles
_tools/seal.py        draws the MoSP mark and the icons
CNAME                 the domain GitHub Pages serves
```

## Writing an article

Add a file to `_posts/` named `YYYY-MM-DD-slug.md`:

```yaml
---
title: But what IS a black hole?
subtitle: An optional one-line standfirst
venue: Submission to SoME 2025      # optional, shown beside the date
author: Ganga Singh Manchanda
category: physics
---
```

The article layout is applied automatically. Put figures in
`assets/posts/<slug>/`. MathJax loads on articles: write `$inline$` and
`$$display$$`. Work in progress goes in `_drafts/`, which is not published.

## The mark and icons

The MoSP mark (`assets/images/mosp-mark.png`), the link-preview image
(`og-image.png`) and the icons (`favicon.png`, `icon-180.png`, `icon-512.png`)
are drawn by `_tools/seal.py`: "MoSP" in Familjen Grotesk SemiBold with the o as
a solid gold disc, and a gold ring around the same **M** for the icons. It reads
`--gold` and `--plum` from the stylesheet, so rerun it if either changes. It
needs Pillow and the variable TTF of Familjen Grotesk from
[Google Fonts](https://fonts.google.com/specimen/Familjen+Grotesk):

```sh
python3 _tools/seal.py "path/to/FamiljenGrotesk[wght].ttf"
```

## Domain and email

Only the `www` name points at GitHub; everything else on the domain, mail
included, stays on Hosting UK.

- DNS is edited in Hosting UK's cPanel (Zone Editor). The one record that
  matters for the site is `www` -> CNAME -> `gangasm.github.io`.
- The bare domain `manchanda.co.uk` still resolves to Hosting UK, where a cPanel
  redirect (Domains -> Redirects, 301, wild card) forwards it to
  `https://www.manchanda.co.uk`. That redirect lives in the hosting account, not
  in this repo.
- Mail is delivered to the bare domain (`MX 0 manchanda.co.uk`). Do not point
  the apex `A` record at GitHub without first giving mail its own hostname, or
  mail to the domain will bounce.

```sh
dig +short www.manchanda.co.uk      # gangasm.github.io, then GitHub's IPs
dig +short MX manchanda.co.uk       # 0 manchanda.co.uk.
curl -sI https://manchanda.co.uk    # 301 to https://www.manchanda.co.uk/
```

## Running it locally

Needs Ruby 3.1 or newer; macOS's built-in Ruby 2.6 is too old
(`brew install ruby`, then put it on your `PATH`).

```sh
bundle install
bundle exec jekyll serve
```

Then open <http://localhost:4000/>.
