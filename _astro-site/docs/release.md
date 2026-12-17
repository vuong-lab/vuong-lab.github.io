# Release and recovery

1. Record the live source and output commits, Pages settings and last successful run. Back up the published files and test restoration off production.
2. **Stop if the workflow still publishes Jekyll `_site`.** Verify the release publishes `_astro-site/dist` and no legacy job can overwrite it.
3. From `_astro-site`, run `npm run build`, then `npm run preview`. Check mobile, Safari, keyboard, screen reader, zoom and old links.
4. Get explicit approval for the tested commit before any merge that triggers deployment. Run the approved workflow once. Verify the live site and record the run.

**Rollback:** Pause releases. Restore the known-good output and recorded Pages settings using the tested recovery process. Verify the public site, then fix or revert the source through review.
