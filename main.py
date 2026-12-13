"""One-line review of being human, written to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "Premium brain included; shame it spends 3 a.m. replaying "
    "one awkward hello from 2019. ★★★☆☆"
)


def render() -> str:
    words = REVIEW.split()
    assert len(words) <= 25, len(words)
    assert len(REVIEW) <= 180, len(REVIEW)
    assert REVIEW.endswith("☆"), REVIEW
    return REVIEW + "\n"


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render(), encoding="utf-8")
    print(render(), end="")


if __name__ == "__main__":
    main()
