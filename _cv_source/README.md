# CV source

The CV text lives in `_includes/cv-body.html`. It is shown on the `/cv/` page (`cv.md`) and rendered into the redacted PDF in `assets/cv/` from `cv.html`, which holds the PDF's own styles. Folders starting with `_` are not published by Jekyll.

To rebuild the PDF: `node _cv_source/render.js $PWD/_cv_source/cv.html "$PWD/assets/cv/Prakhar Singh - Redacted CV for Website - Nov 2026.pdf"` (needs Playwright). Then bump `?v=` in `work.md` and `cv.md`.
