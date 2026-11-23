---
name: handoff
description: Writes the current state into STATUS.md (done, in progress, next, blockers, gotchas) so a teammate or a fresh Claude session can continue seamlessly. Use before ending a session, before compaction, or at a shift change.
---

# Handoff

Recent work:
!`git log --oneline -10`
!`git status --short | head -20`

Update `STATUS.md` (keep it under 40 lines):
- **Phase** and **Last updated** (current time), **Demo-ready?** yes/no and why
- **Done:** what now works (user-visible), newest first
- **In progress:** exact task, files touched, branch, and the very next command to run
- **Next up:** ordered list
- **Blockers / risks**

If you learned a non-obvious lesson this session (a library quirk, a data trap), append it
to the Gotchas section of `CLAUDE.md` in one line. Then commit `STATUS.md` (and `CLAUDE.md`).
