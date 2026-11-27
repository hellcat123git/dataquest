"""SessionStart hook: a short live briefing (stdout is added to Claude's context).

Runs on startup, resume and after compaction, so the deadline and repo state are always fresh.
"""

from _common import countdown, git

lines = []
if cd := countdown():
    lines.append(
        f"Time to deadline: {cd}. Prioritise the demo script; after T-6h only fix, don't add."
    )
else:
    lines.append("No DEADLINE= set in HACKATHON.md yet (run /kickoff).")
branch = git("branch", "--show-current")
dirty = [line for line in git("status", "--porcelain").splitlines() if line]
lines.append(
    f"Branch: {branch} · uncommitted files: {len(dirty)} · last commit: {git('log', '-1', '--format=%s (%cr)')}"
)
if len(dirty) > 15:
    lines.append("Many uncommitted changes: consider /ship before starting new work.")
print("\n".join(lines))
