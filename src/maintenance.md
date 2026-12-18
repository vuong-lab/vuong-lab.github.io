# Vuong Lab website maintenance

While testing, select astro-redesign in GitHub. Never edit main directly. Use a separate branch and pull request for edits. Ask the maintainer to run redesign checks on the proposed changes before release. Never publish private or unapproved material.

## Routine edits
- People: open _members and edit the appropriate Markdown file. Preserve its filename so bookmarks keep working. For alumni use group: past. Check the People page and profile afterward.
- News: copy an existing _posts entry, use YYYY-MM-DD-unique-name.md and retain category: news. Check its date and links on Lab Life.
- Photos: upload approved originals to images/events with unique filenames. Copy an entry in _data/events.yaml and replace its name, image path and description. Preserve spacing and capitalization. For albums use folder instead of image, cover.jpeg and numbered photos. Check captions and swipe order. Drive sync is not enabled.
- Publications: request source corrections in _data/sources.yaml, not just the generated citations file. Review regeneration and confirm title, authors, year, DOI and full-text destination against the paper. Keep corrections separate from originals.

## Monthly review
Open Actions → External link review. Read links.md even on green. Check redirects and reported failures manually; publisher restrictions alone do not mean a link is broken. Test the onboarding document separately as an intended reader. Never broaden its sharing permissions to pass a check.

## Before release
Record date, device, browser, page, expected and actual result. On a preview, use Tab, Shift+Tab, Enter and Escape for the menu and gallery. Check focus returns to the opener. With VoiceOver in Safari or NVDA in Firefox, check headings, scientific image descriptions, search counts and album positions. Test 200% and 400% browser zoom, long captions and real phone scrolling versus swiping. Verify an old member link and a news bookmark. Report failures with screenshots and commit ID. Do not deploy if blocked; ask the maintainer to revert the offending commit on the review branch and retest.
