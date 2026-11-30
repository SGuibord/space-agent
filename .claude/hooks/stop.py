#!/usr/bin/env python3
"""Stop hook — refuses a "done" that verified nothing.

**What this hook can and cannot do.** It measures nothing itself; it cannot run
your test suite. What it knows is that a branch carries commits and that no
verification has been recorded. It then refuses to let the session close in
silence. This is a reminder with teeth, not a check: `validate` does the
measuring.

**The attempt counter.** The refusal is worth one per branch. On the second
stop it lets you through with a warning. A guard that blocks forever gets
worked around, and a workaround turned habit is worth less than nothing.

The marker: `.claude/logs/verified/<branch>` — dropped once the work is
verified. `validate` green is the usual reason; a change that runs nothing —
documentation, a plan, a skill — is a reason too, and writing it in the marker
takes a line.
"""
import os
import subprocess
import sys


def git(*args: str) -> str:
    root = os.environ.get("CLAUDE_PROJECT_DIR") or "."
    try:
        r = subprocess.run(
            ["git", "-C", root, *args],
            capture_output=True, text=True, timeout=10,
        )
        return r.stdout.strip() if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def _state_dir() -> str:
    root = os.environ.get("CLAUDE_PROJECT_DIR") or "."
    return os.path.join(root, ".claude", "logs", "verified")


def _default_branch() -> str:
    """The trunk this project merges into, whatever it is called."""
    head = git("symbolic-ref", "--short", "refs/remotes/origin/HEAD")
    if head:
        return head.rsplit("/", 1)[-1]
    for name in ("main", "master"):
        if git("rev-parse", "--verify", "--quiet", name):
            return name
    return "main"


def main() -> int:
    branch = git("branch", "--show-current")
    trunk = _default_branch()

    # On the trunk, or detached: nothing to say.
    if not branch or branch == trunk:
        return 0

    commits = git("log", "--oneline", "%s..HEAD" % trunk)
    if not commits:
        return 0

    n = len(commits.splitlines())
    folder = _state_dir()
    slug = branch.replace("/", "-")
    marker = os.path.join(folder, slug)
    counter = os.path.join(folder, slug + ".refused")

    # Verification recorded: the gate is passed, ask nothing again.
    if os.path.exists(marker):
        return 0

    if not os.path.exists(counter):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(counter, "w", encoding="utf-8") as f:
                f.write(branch)
        except OSError:
            return 0  # without on-disk state, never block in a loop

        # Plain ASCII: this runs on every stop, including on a Windows console
        # in a legacy code page, where a UnicodeEncodeError would be blocking.
        print(
            "VERIFICATION GATE: %d commit(s) on '%s', nothing verified.\n"
            "  A green editor is not a passing test suite, and a merge is not a\n"
            "  deployment. Run `validate`, then drop the measurement:\n"
            "    .claude/logs/verified/%s\n"
            "  If the change runs nothing -- documentation, a plan, a skill --\n"
            "  dropping the marker with that reason is enough." % (n, branch, slug),
            file=sys.stderr,
        )
        return 2

    # Second stop: let it through, but say so.
    rca_done = git("diff", "--name-only", "%s...HEAD" % trunk, "--", "docs/rca")
    reminder = "" if rca_done else (
        "\n  If an incident was diagnosed, `rca` turns it into a rule, a guard\n"
        "  and a sweep of the codebase."
    )
    print("VERIFICATION GATE passed without measurement on '%s'.%s" % (branch, reminder),
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
