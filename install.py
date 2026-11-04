#!/usr/bin/env python3
"""
Top-level installer for the merged statusline repo.

Offers each sub-installer (claude/install.py, codebuddy/install.py) in order
and runs it only if confirmed. No validation is performed on the answers or
on the sub-installer's exit code -- just run what the user confirms.
"""

import os
import subprocess
import sys

# Sub-installers, in the order they should be offered.
SUB_INSTALLERS = [
    ("Claude Code", "claude/install.py"),
    ("Code Buddy", "codebuddy/install.py"),
]


def prompt(message):
    """Ask a yes/no question. No strict validation: any answer starting with
    y/Y (or 'yes' / '是') counts as yes, everything else is treated as no."""
    try:
        answer = input(message + " [y/N]: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print()
        return False
    return answer in ("y", "yes", "是")


def run_installer(label, rel_path):
    here = os.path.dirname(os.path.abspath(__file__))
    script = os.path.join(here, rel_path)
    if not os.path.isfile(script):
        print("[skip] " + label + ": " + rel_path + " not found")
        return
    print()
    print("=== Running " + label + " installer (" + rel_path + ") ===")
    # Run directly; exit code is intentionally NOT checked (no verification).
    subprocess.run([sys.executable, script])


def main():
    print("Merged statusline installer")
    print("I'll offer each sub-installer in order. Say y/N to each.")
    print()
    for label, rel_path in SUB_INSTALLERS:
        if prompt("Run the " + label + " installer?"):
            run_installer(label, rel_path)
        else:
            print("[skip] " + label + " installer")
    print()
    print("All done.")


if __name__ == "__main__":
    main()
