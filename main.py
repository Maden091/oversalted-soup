ENTRY = """1. Stir well, then ladle out 1 cup (240 ml) of salty broth and discard it.
2. Add 1.5 cups (360 ml) unsalted water or unsalted vegetable stock plus 1 medium peeled, 1 cm-diced raw potato (150 g); simmer 10 minutes until tender.
3. Taste at minute 10. If still too salty, stir in 0.5 cup (120 ml) water and 1 cup (150 g) frozen peas; simmer 4 minutes.
4. Remove from heat and stir in 1 tablespoon (15 ml) lemon juice and 1 tablespoon (15 g) unsalted butter. Taste at minute 16.
Why it works: Dilution lowers salt concentration while unsalted bulk, acid, and fat rebalance flavor."""


def validate_entry(text: str, max_words: int = 120) -> int:
    """Validate that the entry is non-empty and within max_words; return word count."""
    if not text or not text.strip():
        raise ValueError("ENTRY must be non-empty")
    word_count = len(text.split())
    if word_count > max_words:
        raise ValueError(f"ENTRY has {word_count} words, exceeding max {max_words}")
    for step in ("1.", "2.", "3.", "4."):
        if step not in text:
            raise ValueError(f"ENTRY is missing numbered step {step}")
    assert word_count <= max_words
    return word_count


def main() -> None:
    validate_entry(ENTRY)
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
