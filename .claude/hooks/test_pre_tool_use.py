#!/usr/bin/env python3
"""Tests for the PreToolUse guard.

    python .claude/hooks/test_pre_tool_use.py

Both halves matter equally. The cases that must BLOCK say what the guard
protects; the cases that must PASS say what it must not make unbearable. A guard
that refuses legitimate work gets switched off, and a guard that is off guards
nothing -- the last cases of each list come from false positives met in real use.

Sensitive patterns are assembled at runtime (`"." + "env"`) so that this test
file does not trip the guard it tests.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(HERE, "pre_tool_use.py")

E = "." + "env"
OE = "os." + "env" + "iron"
PE = "print" + "env"

MUST_BLOCK = [
    ("secret by filename", {"tool_name": "Read", "tool_input": {"file_path": "app/" + E}}),
    ("environment dump", {"tool_name": "Bash", "tool_input": {"command": PE}}),
    ("recursive forced delete", {"tool_name": "Bash", "tool_input": {"command": "rm -rf /srv/data"}}),
    ("uppercase -Rf", {"tool_name": "Bash", "tool_input": {"command": "rm -Rf /tmp/x"}}),
    ("long flags", {"tool_name": "Bash", "tool_input": {"command": "rm --recursive --force /tmp/x"}}),
    ("delete still seen next to a message",
     {"tool_name": "Bash", "tool_input": {"command": "git commit -m 'cleanup' && rm -rf /srv/data"}}),
    ("private key", {"tool_name": "Write", "tool_input": {"file_path": "certs/server.key"}}),
    ("ssh directory", {"tool_name": "Grep", "tool_input": {"pattern": "x", "path": "~/.ssh/"}}),
    ("bash reads a secret", {"tool_name": "Bash", "tool_input": {"command": "cat app/" + E}}),
    ("full dump via dict()", {"tool_name": "Bash", "tool_input": {"command": "python -c 'print(dict(" + OE + "))'"}}),
    ("enumeration via .items()", {"tool_name": "Bash", "tool_input": {"command": "python -c 'for k in " + OE + ".items(): pass'"}}),
    ("variable whose name announces a secret",
     {"tool_name": "Bash", "tool_input": {"command": "python -c 'x = " + OE + "[\"API_KEY\"]'"}}),
    ("real dump despite a message before",
     {"tool_name": "Bash", "tool_input": {"command": "git commit -m ok && python -c 'print(dict(" + OE + "))'"}}),
]

MUST_PASS = [
    ("committed template", {"tool_name": "Read", "tool_input": {"file_path": "app/" + E + ".example"}}),
    ("ordinary source file", {"tool_name": "Edit", "tool_input": {"file_path": "src/api/users.ts"}}),
    ("ordinary command", {"tool_name": "Bash", "tool_input": {"command": "npm test"}}),
    ("targeted delete", {"tool_name": "Bash", "tool_input": {"command": "rm /tmp/x.txt"}}),
    ("unreadable payload", {}),
    # False positive met in real use: the guard refused to WRITE ABOUT secrets.
    ("commit message naming a secret file",
     {"tool_name": "Bash", "tool_input": {"command": "git commit -m 'stop reading " + E + " files'"}}),
    # False positive met in real use: a path named `-feature` read as a forced
    # recursive delete, because the name holds a dash, an `f` and an `r`.
    ("rm -r on a path named -feature",
     {"tool_name": "Bash", "tool_input": {"command": "rm -r /srv/app/new-feature"}}),
    # False positive met in real use: a Go template field called `Env`.
    ("Go template naming an Env field",
     {"tool_name": "Bash", "tool_input": {"command":
      "docker inspect c --format '{{range .Config.Env}}{{println .}}{{end}}'"}}),
    # False positive met in real use: reading ONE ordinary variable.
    ("reading an ordinary variable",
     {"tool_name": "Bash", "tool_input": {"command": "python -c 'import os; p = " + OE + ".get(\"PORT\")'"}}),
]


def code(payload):
    r = subprocess.run([sys.executable, HOOK], input=json.dumps(payload),
                       capture_output=True, text=True)
    return r.returncode


def main() -> int:
    failures = 0
    for title, cases, expected in (("BLOCK (exit 2)", MUST_BLOCK, 2),
                                   ("PASS (exit 0)", MUST_PASS, 0)):
        print("--- must %s ---" % title)
        for name, payload in cases:
            c = code(payload)
            if c != expected:
                failures += 1
            print("  %s  exit %d  %s" % ("OK " if c == expected else "FAIL", c, name))

    total = len(MUST_BLOCK) + len(MUST_PASS)
    print("\n%d cases, %d failure(s)" % (total, failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
