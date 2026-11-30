#!/usr/bin/env python3
# Python >= 3.8. Aucune dependance hors bibliotheque standard :
# ce hook doit tourner partout ou une session tourne.
"""
PreToolUse hook — the deterministic guardrail.

Fires BEFORE every matched tool call. It inspects what the agent is about to do
and, if the call crosses a line you never want crossed, blocks it: print the
reason to stderr and exit(2). Claude Code stops the tool and hands the reason
back to the agent, so it adapts instead of doing the thing.

Two guarantees ship here:
  1. The agent can never reach your secrets — not the env file, not the other
     credential files (ssh keys, .pem, .aws, .netrc, credentials.json), and not
     by dumping the process environment. Committed `.env.example` is allowed.
  2. The agent can never run a destructive `rm -rf`.

Everything else is allowed (exit 0). The hook FAILS OPEN: any unexpected error
exits 0, so a bug in this script can never brick your session.

MAKE IT YOURS: the two `is_*` functions below are the entire policy. Add your own
(protected paths, prod config, lockfiles, migrations) by hand, or describe the
guarantee you want in plain English and have your agent write it for you.

A note on coverage: the hook is GUARANTEED to run — what it CATCHES is only as
good as the checks below. This blocks the obvious routes, not every conceivable
one. The hook is the enforcement point; you still own the coverage.
"""

import json
import re
import sys

# Committed template files that are safe to read. Everything else that looks like
# an env file is treated as real secrets. Change this one line if your repo uses a
# different convention (e.g. add ".env.sample" or ".env.template").
ENV_TEMPLATE_SUFFIXES = (".env.example",)

# Secrets do not only live in `.env` — these are the other usual homes.
SECRET_PATH = re.compile(
    r"\.env\b|\.pem$|\.key$|id_rsa|id_ed25519|\.ssh/|\.aws/credentials|\.netrc|credentials\.json",
    re.IGNORECASE,
)

# ...and they do not only live in FILES. Each of these reads them straight out of
# the process environment, which a file-only guard waves right through.
ENV_DUMP = (
    re.compile(r"\bprintenv\b", re.IGNORECASE),
    re.compile(r"^\s*env\s*(\||>|$)", re.IGNORECASE),            # bare `env`, maybe piped
    re.compile(r"\becho\b.*\$\{?[A-Z_]*(KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL|API)", re.IGNORECASE),
    # Reading ONE variable is not dumping the environment. Fetching an ordinary
    # variable is everyday code; what must raise the alarm is the full dump, or
    # reading a variable whose very name announces a secret.
    re.compile(r"(dict|list|json\.dumps|pprint|print)\s*\(\s*(os.environ|process\.env)\b", re.IGNORECASE),
    re.compile(r"(os.environ|process\.env)\.(items|keys|values|copy|to_dict)\b", re.IGNORECASE),
    re.compile(r"(os.environ|process\.env|ENV)[\[.(]\s*[\x22\x27]?[A-Z_]*(KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL)", re.IGNORECASE),
)

# A Go template (`{{.Config.Env}}`) or a Jinja one names a FIELD, not a file.
# `docker inspect --format` is full of them, and a field called `Env` used to
# trip the env-file pattern. Strip them before analysing: a guard that stops you
# inspecting a container gets switched off.
TEMPLATE = re.compile(r"\{\{.*?\}\}", re.S)

# The value of a `-m`, `--description`, `--body` or `--title` is PROSE: a commit
# message, a PR body. It is never executed. Analysing it means forbidding you to
# WRITE about security -- and that was this guard's very first defect.
#
# It is NOT stripped before the delete check: a forced recursive delete is still
# searched across the whole command, including whatever a substitution might
# slip into it.
PROSE = re.compile(
    r"(?:-m|--message|--description|--body|--title)\s+"
    r"(\x27[^\x27]*\x27|\x22(?:[^\x22\\]|\\.)*\x22)",
    re.S,
)

BLOCKED_ENV_MESSAGE = (
    "BLOCKED: access to secrets is not allowed.\n"
    "Read a committed .env.example template instead."
)
BLOCKED_RM_MESSAGE = "BLOCKED: refusing to run a recursive-force delete (rm -rf)."


def _is_template(path: str) -> bool:
    return path.endswith(ENV_TEMPLATE_SUFFIXES)


def is_secret_access(tool_name: str, tool_input: dict) -> bool:
    """True if the call would reach a credential — by file OR by environment."""
    # File tools: check the path argument.
    if tool_name in ("Read", "Edit", "MultiEdit", "Write", "NotebookEdit"):
        path = tool_input.get("file_path", "").replace("\\", "/")
        return bool(SECRET_PATH.search(path)) and not _is_template(path)

    # Search tools: block reading secrets out via a pattern or a scoped path.
    if tool_name in ("Grep", "Glob"):
        target = f"{tool_input.get('pattern', '')} {tool_input.get('path', '')}".replace("\\", "/")
        return bool(SECRET_PATH.search(target)) and ".env.example" not in target

    # Bash: the command may name a credential file OR dump the environment.
    if tool_name == "Bash":
        raw = tool_input.get("command", "").replace("\\", "/")
        command = PROSE.sub(" ", TEMPLATE.sub(" ", raw))
        if any(p.search(command) for p in ENV_DUMP):
            return True
        return bool(SECRET_PATH.search(command)) and ".env.example" not in command

    return False


def is_dangerous_rm(tool_name: str, tool_input: dict) -> bool:
    """True if a Bash command is a recursive-force delete (rm -rf and variants)."""
    if tool_name != "Bash":
        return False
    # Flags are read as ARGUMENTS of `rm`, never as substrings. Searching for a
    # flag-like pattern anywhere in the command reads `new-feature` as a forced
    # recursive delete: the name holds a dash, an `f` and an `r`. A guard that
    # refuses a path because of how it is spelled gets switched off within the
    # week, and a guard that is off guards nothing.
    tokens = tool_input.get("command", "").lower().split()
    for i, token in enumerate(tokens):
        if token.rsplit("/", 1)[-1] != "rm":
            continue
        recursive = force = False
        # Flags precede the paths and stop at the first `--`.
        for nxt in tokens[i + 1:]:
            if nxt == "--":
                break
            if not nxt.startswith("-"):
                continue
            if nxt.startswith("--"):
                recursive |= nxt in ("--recursive", "--dir")
                force |= nxt == "--force"
            elif re.fullmatch(r"-[a-z]+", nxt):
                # tokens are lowercased: `-Rf` arrives here as `-rf`
                recursive |= "r" in nxt[1:]
                force |= "f" in nxt[1:]
        if recursive and force:
            return True
    return False


def main() -> None:
    try:
        data = json.load(sys.stdin)
        tool_name = data.get("tool_name", "")
        tool_input = data.get("tool_input", {})

        if is_secret_access(tool_name, tool_input):
            # exit 2 = block the tool; stderr goes back to the agent as the reason.
            print(BLOCKED_ENV_MESSAGE, file=sys.stderr)
            sys.exit(2)

        if is_dangerous_rm(tool_name, tool_input):
            print(BLOCKED_RM_MESSAGE, file=sys.stderr)
            sys.exit(2)

        sys.exit(0)  # allow

    except Exception:
        # Fail open — never let a hook error stop the agent from working.
        sys.exit(0)


if __name__ == "__main__":
    main()
