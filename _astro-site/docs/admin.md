# Website maintenance

- Review the proposed branch. Check changed files, photo permissions and affected pages.
- Papers: edit `_data/sources.yaml`, regenerate citations and verify authors, DOI and links. Do not edit generated citations alone.
- Research: check `research/index.md` and `index.md` together. Preserve anchors.
- Branding: `_astro-site/public/vuong-header.svg` and `vuong-icon.svg`. Check both tab themes.

From `_astro-site`, run `npm run dev` to preview. Open the printed URL. Stop with Ctrl+C. Run `npm run build` and check the final audit before approving.

Monthly: read `links.md` in External link review. Check failures manually and test onboarding access without widening permissions.
