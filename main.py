"""Write the one-line entry for u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8.

Craft notes: the joke escalates by treating trivial output as if it needs
enterprise-grade rollback, internationalisation, and a scapegoat format.
Each clause raises the absurdity, so the YAML blame lands as the excuse.
"""
from pathlib import Path

ENTRY = "The 400-line config lets us roll back 'hello world' to 'hello' in an emergency, localize the comma we haven't added, and blame YAML if anyone asks why."
MAX_CHARS = 300

def main() -> None:
    assert ENTRY.strip(), "entry is empty"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding whitespace"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars over {MAX_CHARS} cap"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)}/{MAX_CHARS} chars -> {out})")

if __name__ == "__main__":
    main()
