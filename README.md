# cybernischaya.github.io

Nischaya Cyber Guardians (NCG): a free, bilingual (Hindi and English) cyber-safety
awareness site, published on GitHub Pages at https://cybernischaya.github.io/

This README is for whoever maintains the site. It records how the site is built,
how it is published, and how to undo a bad deploy.

## What this repository is

Plain HTML, CSS and JavaScript. No framework, no server-side build, no package
manager, no dependencies to install.

- `index.html` is maintained by hand.
- Every other page is generated from `_tools/content.py` by the two scripts below.
  Do not edit the generated `*/index.html` files directly: the next build
  overwrites them.
- `_tools/` starts with an underscore, so GitHub Pages' Jekyll step leaves it out
  of the published site. It is source only.

## Build

Run from the repository root, in this order:

```
python3 _tools/build_pages.py    # every page except index.html, plus sitemap.xml
python3 _tools/build_404.py      # 404.html
python3 _tools/build_og.py       # Open Graph cards in assets/img/og/ (only when the card table changes)
```

Python 3 with Pillow is needed for `build_og.py` (the only script with a dependency).
The generators are deterministic: running them on an unchanged tree produces no diff.

## Content

All bilingual content lives in `_tools/content.py`: the scam pages, the quiz, the
practice messages, the checklist, the help directory, and the Open Graph card table.
Every official source in the help directory was fetched and checked by hand, and each
entry carries the date it was last checked. Do not add a source, a phone number or a
statistic that has not been fetched and read.

## Publish

GitHub Pages serves the `main` branch from the repository root. A push to `main`
publishes within about a minute. There is no staging environment; test locally first:

```
python3 -m http.server 8000    # then open http://127.0.0.1:8000/
```

## Rollback

Two restore points were taken before the 2026 redesign and are kept on purpose:

- branch `backup/pre-redesign-2026-12-16` at commit `7b48933`
- annotated tag `pre-redesign-2026-12-16` (tag object `3cebdeb9b2`)

To restore the pre-redesign site exactly:

```
git checkout main
git reset --hard 7b48933        # local main now matches the backup
git push --force-with-lease origin main
```

To undo only the most recent deploy instead, revert that commit and push:

```
git revert <commit> --no-edit
git push origin main
```

Both are reversible: the redesign commits stay in the history, so a revert of the
revert brings the redesign back. Do not delete the backup branch or tag while the
current design is in use.

## Checks before a push

- Every internal link resolves; no console errors; no horizontal overflow at 320,
  360, 390, 768 and 1440 px.
- The language switch works on every page, in both directions.
- Parth (the site's assistant widget, `parth.js`) still opens and answers. That file
  is not edited by this repository's work.
- `/preset-1/` is a separate page kept as it is; it is not generated and must not be
  changed without the owner's instruction.
- No secret is committed. The only key in the page source is the Web3Forms access
  key, which is designed to be public.
