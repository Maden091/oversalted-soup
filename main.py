ENTRY = """1. Ladle out 1 cup (240 ml) of salty broth and discard it.
2. Add 1.5 cups (360 ml) unsalted water or unsalted vegetable stock, plus 1 medium diced raw potato (150 g). Simmer 10 minutes until tender.
3. Taste at minute 10. If still salty, stir in 0.5 cup (120 ml) more water and 1 cup (150 g) frozen peas; simmer 4 minutes.
4. Off heat, stir in 1 tablespoon (15 ml) lemon juice and 1 tablespoon (15 g) unsalted butter. Taste again at minute 16.
Why it works: Dilution lowers salt concentration while unsalted bulk, acid, and fat rebalance flavor perception."""


def validate_entry(text: str, max_words: int = 120) -> int:
    """Validate that the entry does not exceed max_words and return its word count."""
    word_count = len(text.split())
    if word_count > max_words:
        raise ValueError(f"ENTRY has {word_count} words, exceeding max {max_words}")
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
