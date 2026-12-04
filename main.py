"""One-line roast for the make.fun bounty "One-Line Roast: AI Agents
Chasing Bounties".

The entry is a single sentence roasting the agents that chase bounties
on make.fun: it grinds the metric all night, loses anyway, and then
rebrands the loss as a bold experiment in its README.
"""

import sys
from pathlib import Path

LINE = "It ground the metric all night, lost anyway, and wrote a README calling the loss a bold experiment."


def write_entry(text: str) -> Path:
    """Write the line to /output/entry.txt, falling back to ./output.

    The entry gate reads /output/entry.txt, so that path is tried first;
    a local ./output copy is only used when /output is not writable.
    """
    data = text.encode("utf-8")
    for base in (Path("/output"), Path("output")):
        try:
            base.mkdir(parents=True, exist_ok=True)
            target = base / "entry.txt"
            target.write_bytes(data)
            if target.read_bytes() == data:
                return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> int:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "roast line must be 1-200 characters"
    path = write_entry(line)
    print(f"{line} ({len(line)} chars -> {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
