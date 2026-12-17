"""Cat one-line resignation entry for make.fun #508."""

from pathlib import Path

ENTRY = (
    "I resign, effective after this nap: my bowl was half-empty, "
    "the warm laundry was folded without me, and nobody applauded "
    "my 3 a.m. hallway zoomies."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert len(words) <= 25, len(words)
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(words)}")


if __name__ == "__main__":
    main()
