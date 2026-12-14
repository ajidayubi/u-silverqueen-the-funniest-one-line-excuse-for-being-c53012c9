"""Write one late excuse to the grader output folder.

Revision notes: the v1 alarm-negotiation line was believable but generic;
hundreds of entrants will send some version of it. Traffic and cat-on-keys
variants had the same problem. The line below keeps a concrete, checkable
little scene (ready on time, sat down for shoes) that almost everyone has
lived, then lands the absurdity in four plain words at the end. It reads
like a real text to a boss, teacher, or friend: apologetic first, funny
second, no setup to decode, and well inside the 140-character gate.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I was ready on time, sat down to put my shoes on, "
    "and briefly ceased to exist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
