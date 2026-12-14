# Zhefeng Cao · academic homepage

The English homepage starts with About Me and a right-hand profile column, followed by a single, reverse-chronological publication list. The CV page and the personal photo slot are intentionally empty.

## Editing

- Edit the biography, photo slot, school and email in `templates/home.html`. When a personal photo is available, replace the empty slot with an image and descriptive alternative text.
- Edit the CV in `templates/cv.html`. The shared header is in `templates/layout.html`.
- Update `publications.json` to add papers, authors in publication order, venues, dates and verified resource links. Each thumbnail in `docs/assets/papers/` has a matching figure source in the data. Entries sort newest first by ISO date. Include the month or day when needed to order papers from the same year.
- Run `python3 build.py` after changing the data or templates. Open `docs/index.html` to preview the result offline. Commit the generated HTML alongside the sources.

## Theme and assets

The site uses the type and color styles from the [Minimal Light static HTML theme](https://github.com/yaoyao-liu/minimal-light/tree/3786d5d480d2cfb1e384ae83bf43752998d78f80/html_source_file) with the About Me and publication layout adapted to this site. The upstream CC0 dedication is in `docs/assets/minimal-light/LICENSE`. Crimson Pro is bundled under the SIL Open Font License in `docs/assets/fonts/OFL.txt`. These licenses apply to the theme and font respectively. Research images are credited by the figure-source links.

## GitHub Pages

Use **Settings → Pages → Deploy from a branch**, then select **main** and **/docs**. All local paths are relative and support project-site URLs. [GitHub Pages documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
