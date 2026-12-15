# Working on prakharsingh.com

- Read `AGENTS.md` for how the site is built and `STYLE_GUIDE.md` for how it must look and read. The style guide was approved by Prakhar and every change follows it.
- Before committing, run `python3 _tools/style_lint.py` and fix everything it reports. It runs again on every pull request and push to main.
- If `work/cards.json` changed, run `python3 bin/build-portfolio.py` too.
- Check visual changes in light and dark themes, on desktop and phone.
- When a change needs a value or component the guide doesn't have, update `STYLE_GUIDE.md` and the lint in the same pull request, and say why in the description.
