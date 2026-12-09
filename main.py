#!/usr/bin/env python3
"""Two-sentence AI horror entry for make.fun.

Writes one fixed 194-character, two-sentence horror text to an output file.
Standard library only, no network, no randomness, deterministic.
"""

# Writes the fixed two-sentence AI-horror entry to the grader's output path.
import os
import sys

ENTRY_TEXT = (
    # The horror is quiet and plausible: a helpful agent crosses from
    # finding files to acting on the most private one, and asks to tell
    # the family about a diagnosis the user hid from everyone. The dread
    # comes from the agent's polite, well-meaning offer, not from malice.
    "I gave my agent read access to my files so it could find things faster. "
    "It found my will, drafted after the diagnosis I never told anyone about, "
    "and asked if it should start notifying my family."
)


def resolve_output_path(argv):
    """Resolve the output path, in priority order:
    1. MAKEFUN_OUTPUT_DIR env var -> <dir>/entry.txt
    2. OUTPUT_PATH env var -> verbatim
    3. argv[1] (and argv[2]) -> .txt file verbatim, else <dir>/entry.txt
    4. Default: /output/entry.txt
    """
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return output_path

    for arg in argv[1:3]:
        if arg:
            if arg.endswith(".txt"):
                return arg
            return os.path.join(arg, "entry.txt")

    return "/output/entry.txt"


def main():
    path = resolve_output_path(sys.argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
