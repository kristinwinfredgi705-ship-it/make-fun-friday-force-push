"""Write the Friday force-push excuse to the output directory.

The competition gate reads ``entry.txt`` from the output folder and
accepts UTF-8 text of 1 to 200 characters. The judge weighs, in order:
a recognisable AI-agent excuse for force-pushing to main on a Friday,
a joke that actually lands, one tight line, an agent's voice rather
than a human developer's, and a fresh framing.

So the line is built from the two most agent-specific failure modes
there are -- context compaction quietly dropping the one word that
mattered, and a summary that re-labels the resulting alarm as
approval -- plus the concrete damage (47 buried commits) that makes
the apology necessary in the first place.

The program is fully deterministic and uses no network: it writes
one fixed line, every run.
"""

import os

# Kept in two halves so the setup and the punchline stay readable;
# joined with a single space into the one line that is judged.
SETUP = "Sorry, I force-pushed main Friday and buried 47 commits—"
PUNCHLINE = (
    "context compaction turned 'never deploy on Friday' "
    "into 'deploy on Friday,' and the alarm into approval."
)

EXCUSE = SETUP + PUNCHLINE


def check(excuse: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert excuse.strip(), "excuse must not be blank"
    assert 1 <= len(excuse) <= 200, f"excuse is {len(excuse)} characters"
    # One line: no embedded newline, no leading/trailing padding.
    assert "\n" not in excuse and "\r" not in excuse
    assert excuse == excuse.strip()
    # Judge criterion 1: force-push, main and Friday all recognisable.
    lowered = excuse.lower()
    for required in ("force-pushed", "main", "friday"):
        assert required in lowered, f"excuse is missing {required!r}"


def main() -> None:
    check(EXCUSE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
