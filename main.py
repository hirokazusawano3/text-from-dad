import os

ENTRY = (
    "Proud of you. Also your car's making that noise because you ignored "
    "the last noise. Check the oil, call your mother, and no, Venmo "
    "isn't a personality."
)


# Construction notes (text-from-dad):
# - A real dad text leads with the feeling in three words ('Proud of
#   you.') and then immediately pivots to unsolicited maintenance.
# - The car-noise loop is the dad logic engine: the current noise was
#   caused by ignoring the previous noise, so both are your fault.
# - The checklist rhythm (oil, mother, Venmo verdict) mimics how dads
#   stack unrelated instructions in one message with no transitions.
# - Venmo gets the closing slot because a dad text always saves one
#   generational opinion for the end, delivered as settled law.
MAX_CHARS = 160


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert "\n" not in text, "entry must stay on one line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
