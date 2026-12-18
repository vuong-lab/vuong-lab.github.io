# Vuong Lab website maintenance

Branch from astro-redesign during testing. Never edit main directly. Open a pull request and ask the maintainer to run checks. Never publish private or unapproved material.

## Routine edits
- People: edit src/content/members without renaming files. For alumni use group: past. Check People and the profile.
- News: copy a src/content/news entry using YYYY-MM-DD-unique-name.md and category: news. Check dates and links on Lab Life.
- Photos: add approved originals with unique names to src/assets/images/events. Copy a src/data/events.yaml entry and update its name, image path and description. Preserve spacing and capitalization. For albums use folder instead of image, cover.jpeg and numbered photos. Check captions and swipe order. Drive sync is not enabled.
- Publications: request corrections in src/data/sources.yaml, not just generated citations. Keep corrections separate from originals. Verify regenerated titles, authors, years, DOIs and full-text destinations against the papers.

## Monthly review
Read links.md in External link review even on green. Manually verify redirects and failures including publisher restrictions. Test onboarding as an intended reader without expanding permissions.

## Before release
Record date, device, browser, page, expected and actual results. Test menu and gallery with Tab, Shift+Tab, Enter and Escape. Check focus returns to the opener. With VoiceOver in Safari or NVDA in Firefox, check headings, scientific image descriptions, search counts and album positions. Test 200% and 400% zoom, long captions and phone scrolling versus swiping. Verify old member and news links. Report failures with screenshots and commit ID. If blocked, do not deploy; ask the maintainer to revert on the review branch and retest.
