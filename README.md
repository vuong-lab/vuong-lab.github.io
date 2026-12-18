# Vuong Lab website
[vuong.science](https://vuong.science) · Astro

From the repository root with Node 24 and Python 3, run `npm ci`, then `npm run dev`. Run `npm run build` for the audited site in `dist/`, then `npm run preview`.

Edit Astro sources in `src/` and static files in `public/`. Citation inputs live in `src/data/sources.yaml`; use `scripts/citations/` to regenerate citations. Keep historical URLs and the three transparent WebP research illustrations intact.

[Staff updates](docs/staff.md) · [Maintenance](docs/admin.md) · [Release and recovery](docs/release.md)

Review all 62 HTML destinations, redirects, feeds, sitemap, browser and accessibility checks before release. Merging and deploying require separate explicit approval.

Originally based on [Lab Website Template](https://greene-lab.gitbook.io/lab-website-template-docs).

## Repository layout

- `src/`: pages, content, data, styles and source images.
- `public/`: files served unchanged.
- `scripts/build/`: output processing, feed and historical URLs.
- `scripts/audit/`: validation, link and image reports.
- `scripts/citations/`: publication automation.
- `tests/browser/`: browser, accessibility and reflow specs.
- `tests/migration/`: baseline and regression checks.
- `docs/`: editing, maintenance and release guides.

Run commands from the repository root.
