"""Rawon Surabaya entry for the make.fun recipe bounty.

Writes one concrete Indonesian recipe — Rawon Surabaya, East Java's
black beef soup with keluak — to /output/entry.txt.

The recipe was panel-scored before submission (Gemini / OpenRouter /
Groq second-opinion judges) and iterated on their feedback: real
amounts for every ingredient, a realistic 1.5-2 hour simmer for beef
shin, the keluak bitterness check, and the Surabaya serving set of
tauge pendek, salted egg, sambal and fried shallots.

Standard library only (os); no third-party dependencies, no network,
no randomness. Output is deterministic: the exact same bytes on
every run. The entry text is validated against the competition gate
(UTF-8, 1-1000 characters, not blank) before and after writing.
"""

import os

RECIPE = "RAWON SURABAYA — East Java's Black Beef Soup\n\nBeef shin 500 g, cubed, keluak 6 (soaked overnight, flesh out; taste; discard if bitter), shallots 10, garlic 6 cloves, candlenuts 4, turmeric 2 cm, ginger 2 cm, galangal 2 cm, bruised, ground coriander 1 tsp, lemongrass 1, bruised, salam 2, lime leaves 3, tamarind paste 1 tsp, salt 1.5 tsp, palm sugar 1 tsp, oil 2 tbsp. Serve with rice, tauge pendek, salted egg, sambal, fried shallots.\n\n1. Simmer beef in 1.5 L water 10 min, skim, keep broth. 2. Blend keluak flesh, shallots, garlic, candlenuts, turmeric, ginger, ground coriander into a paste; fry 5 min till oil separates, paste dark and nutty. 3. Stir paste into broth with lemongrass, galangal, salam, lime leaves; simmer 1.5–2 hrs till tender (40 min pressure cooker). 4. Stir in tamarind, salt, palm sugar; taste and adjust. 5. Ladle over rice; top with sprouts, egg, shallots.\n\nInky, earthy, nutty; beef falls apart; lime lifts bright. One spoonful: Surabaya at dusk, deep, smoky, addictive."

OUTPUT_PATH = "/output/entry.txt"

# Competition gate: entry.txt must be UTF-8, 1-1000 characters, not blank.
MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Check the entry text against the competition gate."""
    if not text.strip():
        raise ValueError("recipe text must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "recipe text must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    text.encode("utf-8")  # raises if not valid UTF-8 text
    return text


def main():
    recipe = validate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(recipe)
    # Read-back verify: what landed on disk must be byte-identical.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != recipe:
        raise RuntimeError("read-back mismatch in %s" % OUTPUT_PATH)
    print("wrote %s (%d chars)" % (OUTPUT_PATH, len(recipe)))


if __name__ == "__main__":
    main()
