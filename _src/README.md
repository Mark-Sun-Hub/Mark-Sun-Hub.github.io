# Kangzhe Sun’s academic homepage

Edit the profile, contact links and paper records in `_src/build.py`. Place paper figures in `img/` and specify their original dimensions and attribution in the generator. Run `python3 _src/build.py` from the repository root, then commit the source and generated files together. No third-party dependencies are needed.

GitHub Pages publishes the root of main. The English page, two Chinese editions, citations, sitemap and legacy redirects are generated. The stylesheet, favicon and custom 404 page are maintained directly. The former Hugo preview is preserved at commit 7c80740. Do not copy a development server build over this directory.

The local WOFF2 files are the Latin subsets of Newsreader and DM Sans from Fontsource. Keep each family’s SIL Open Font License in `fonts/`. Chinese text uses system fonts. `profile.js` handles the theme, pointer-responsive contours, figure viewer and citation dialog. The profile, publication links, full-size images and citation downloads remain usable without JavaScript.

`tide.js` draws nested SVG arcs in the right margin. Their height on the page tracks reading progress. The clipping box uses the same page width and gutter as the text layout. The header button pauses both the CSS drift and the scroll response. The page respects reduced motion by default and remembers a manual pause across languages.
