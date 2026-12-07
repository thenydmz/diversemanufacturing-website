# diversemanufacturing.com

Static website for Diverse Manufacturing (Georgetown, Indiana). Plain HTML, CSS and JavaScript; no build step.

## Layout

- `site/` is what Netlify publishes. One `.html` file per page.
- `site/photos/`, `site/videos/` hold web-compressed copies of the original photos and hero video (WebP and H.264). Originals stay in the local `D:\Diverse Website` folder.
- `partials/header.html` and `partials/footer.html` are the shared header and footer.
- `tools/sync_partials.py` copies the header and footer into every page.

## Changing the header or footer

1. Edit `partials/header.html` or `partials/footer.html`.
2. Run `python tools/sync_partials.py`.
3. Commit. Netlify publishes the new version automatically.

`python tools/sync_partials.py --check` reports any page whose header or footer is out of date.

## Quote form

The form on `contact.html` is a Netlify Form named `quote`. Submissions (with an attachment up to 8 MB) appear in Netlify under **Forms**. Set an email notification to rfq@diversemanufacturing.com in **Site configuration > Notifications > Emails and webhooks > Form submission notifications**.

## Adding a page

Copy a similar page, keep the `<!--header-->` and `<!--footer-->` markers, run the sync script, and add the page to `site/sitemap.xml`.
