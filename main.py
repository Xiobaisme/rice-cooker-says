"""What Your Rice Cooker Has Been Waiting to Say.

Writes the single line the rice cooker would finally deliver after
years on the counter, to /output/entry.txt.

Pure standard library only: no third-party packages, no network.
The line is assembled from named fragments, so the text lives in
pieces and the builder is what puts the confession together.
Every run produces byte-identical output.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The confession, in the order the rice cooker finally says it:
# the accusation it endured, the evidence, the signal, the verdict.
FRAGMENTS = (
    "Six years you blamed me for the burnt rice, ",
    "scraped the pot, and ate it anyway. ",
    "Tonight the keep-warm light blinks twice: ",
    "it was never me.",
)


def assemble_line(fragments) -> str:
    """Join the named fragments into the cooker's single line."""
    line = "".join(fragments)
    if not line.endswith("."):
        raise ValueError("assembled line must end with a full stop")
    return line


def build_entry() -> str:
    """Return the finished entry text."""
    return assemble_line(FRAGMENTS)


def write_entry(text: str, destination: Path = OUTPUT_PATH) -> None:
    """Write the entry text to its destination, creating parents."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
