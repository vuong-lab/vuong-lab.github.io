# Release and recovery

Record live source and output commits, Pages settings and last successful run. Back up output and test restoration offline. Stop unless release uses root dist/ and no legacy publisher can overwrite it. From root run npm ci, npm run build and npm run preview. Check mobile, Safari, keyboard, screen reader, zoom and old links. Require explicit approval before merging and deploying the tested commit. Run the approved manual release once on main, verify and record it.

## Before publishing

- Confirm the tested commit matches main. Review browser, accessibility, publication and link reports and all 62 baseline destinations.
- Review dependency warnings separately. A successful build does not resolve them.
- Citation updates and build checks do not publish the site. Recheck the commit after any automated citation changes.
- Only after separate deployment approval, manually dispatch Astro release on main with publish enabled. Leave publish disabled for packaging only.

## Rollback

Pause releases, restore known-good output and Pages settings, verify live pages and review the source fix or revert.
