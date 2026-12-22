# Prakhar Singh — Personal Website (Jekyll)

This is a minimal, fast, and low-maintenance personal site using **GitHub Pages** with its own lightweight layouts and styles (no theme). See `AGENTS.md` for the structure.

## Quick Deploy (no local Ruby setup needed)

1. Create a new GitHub repository. If you want a user site, name it **`<your-username>.github.io`**.  
   Otherwise any repo name works; we'll use GitHub Pages with “Deploy from a branch.”
2. Upload all the files in this folder to the root of the repo.
3. In GitHub: **Settings → Pages**  
   - Source: **Deploy from a branch**  
   - Branch: **main** (or default branch) / **root**  
4. Open the URL shown in the Pages panel once it’s deployed.

### Optional: connect your custom domain
- Buy `prakharsingh.com` (or your choice). In **Settings → Pages**, add it under **Custom domain**.  
- Set **CNAME** at your domain registrar to your GitHub Pages hostname (e.g., `username.github.io`) and enable HTTPS.

## Editing content
- Add/edit pages in Markdown (`.md`): `index.html`, `about.md`, `work.md`, `personal.md` (and optionally `writing.md` for blog posts).
- New posts go in `_posts/` with filenames like `YYYY-MM-DD-title.md`.
- Your CV PDF lives at `assets/cv/Prakhar Singh - Redacted CV for Website - Nov 2026.pdf`. Link to it from the Work page.

## SEO & AI readability
- `jekyll-seo-tag`, `jekyll-feed`, and `jekyll-sitemap` are enabled.
- Person **JSON-LD** is injected via `_includes/head-custom.html`.

## Deploys
- Pushing to `main` triggers the GitHub Pages "pages build and deployment" run. Re-running an old run rebuilds its original commit, so if a merge did not trigger a build, push a new commit instead.
