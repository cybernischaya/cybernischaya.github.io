# Preset 1 (the site as it was before the scroll-animation version)

Snapshot of the whole working tree at commit 7a399ee on main.

- index.html is byte-identical to the page that was live at that commit.
- README.md is the repository readme from the same commit.

## How to go back to preset 1 in one step

From a clone of this repository:

    git checkout 7a399ee -- index.html
    git commit -m "Restore preset 1"
    git push

Or, from this folder:

    cp preset-1/index.html index.html && git commit -am "Restore preset 1" && git push

GitHub Pages serves the new commit within about a minute.

## What preset 1 contains

- Single page, all CSS and JS inline, no external assets.
- Contact form posting to Web3Forms with access key
  6cb97ab9-712b-46ad-b622-91a57ad12d48 (public by design, it sits in the page source).
- The form is the same one in both presets: Web3Forms account cybernischaya@gmail.com,
  form "NCG website contact", 250 submissions a month on the free plan. Its settings and
  stored submissions live in that dashboard, not in this repository, and switching
  presets does not touch them.
- Helplines 1930 / 112 / 181, the money-first line, the OTP warning, the Instagram button,
  the Hindi/English toggle and the Cloudflare Web Analytics beacon.
