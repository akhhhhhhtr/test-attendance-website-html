# From a daily roster to club meetings

## Ready now · One roll call per day

Trace a click from one member's form through the database and back. Mark two people, change one status, clear the other and reload. Explain why Clear and Absent mean different things. See [TECH_STACK.md](TECH_STACK.md).

## Next · Finish the three exercises

Use [PLAN.md](PLAN.md) to add a count of people in the room, a completion message and a date-specific late count. Demonstrate why “marked” and “here” can be different numbers.

## Then · Manage the roster

Design a separate organizer page for adding a member, correcting a name and retiring a member. Keep name entry out of roll call. Preserve IDs and old marks. Decide when membership starts and ends so a new person won't appear on last month's roster. The starter currently displays the same six members on every date.

**Check** — Two members with the same name can have different marks. Retiring one preserves earlier attendance. Add tests for a roster size other than six.

## Later · Multiple meetings and reports

Introduce a meetings table with an ID, title and start time. Link each mark to a meeting ID. Enforce one row per member and meeting. Practice migrating a copy of the daily data, keeping the original file for comparison.

**Check** — A member may be Present in the morning and Late in the afternoon. A correction affects only its own meeting. Agree on how to count excused and unmarked entries before calculating attendance rates.

## Before using real records

Keep fictional data until organizers agree on access and retention. Add sign-in, permission checks, form protection, a correction history and a way to restore backups. Check that an unauthorized visitor cannot view or edit attendance and that simultaneous edits cannot silently erase an organizer's correction.

If the club later tries RFID, map a fake card code to a member ID first. Reuse the roll-call rules, test repeated scans, and keep manual correction available.
