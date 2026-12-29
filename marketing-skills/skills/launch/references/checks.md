# Launch checks

## Announcing shipped code
- Read merged pull requests and the changelog for the window.
- For each change write "You can now ..." or "... no longer ...". Cannot? It is not news.
- Announce only what users can use today, not work behind a flag or undeployed.
- State partial work as partial. Use numbers only if measured.
- List existing claims the change made false (limits, prices, plan names, integrations) and fix them.

## New or changed site
- [ ] Every form and the main action tested end to end, and the result arrives.
- [ ] Counting fires on the completed action, not the click.
- [ ] Production is indexable; staging is not.
- [ ] Old URLs redirect.
- [ ] Works on a phone and inside social apps' browsers.
- [ ] Link preview shows the right title and image.
- [ ] Rollback is known and has been tried.

## Launch day
- [ ] Links, signup, checkout and docs work right before each post.
- [ ] Errors and signups are being watched.
- [ ] You know which free-tier or provider limits a spike would hit, and who can raise them.
- [ ] If a "pause if" condition is met: stop queued posts, tell the owner, say what is true publicly.
- [ ] End of day: open questions and incidents have an owner and next update time.
