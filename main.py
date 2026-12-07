"""Write the 2027 forecast from entry.txt to /output/entry.txt.

entry.txt holds the forecast line. This program copies it verbatim
to the path the scorer reads, without adding or removing a word.
"""

from pathlib import Path


def fetch_forecast():
    folder = Path(__file__).resolve().parent
    return (folder / "entry.txt").read_text(encoding="utf-8")


def publish():
    line = fetch_forecast()
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    print(f"forecast published: {len(line)} characters")


if __name__ == "__main__":
    publish()
