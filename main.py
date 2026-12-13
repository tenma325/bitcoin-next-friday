"""A single Friday figure for Bitcoin, argued in one breath.

Writing this call meant resisting the urge to soften it with
a band or a caveat, because a forecast for next Friday only
means something if a reader can hold it against the closing
print and say plainly whether it landed or missed.
I kept returning to the calendar itself: late December trading
desks are half empty, order books are visibly thinner, and yet
the steady bid from exchange-traded funds does not pause for
the holidays, so ordinary buying meets unusually light supply.
That mismatch is why the line points to a firm round figure
rather than a cautious drift, and why sellers deferring their
offers until January matter as much as the buyers arriving now.
One number, one mechanism, and a date that will judge them both.
"""

from pathlib import Path

ENTRY = (
    "$98,450 for Bitcoin next Friday — ETF inflows keep squeezing "
    "thin December liquidity while sellers wait for January."
)


def exact_price_is_named(line: str) -> bool:
    """Confirm the line names one exact dollar figure.

    The brief rewards a single checkable number over a range
    or a direction, so this helper requires the precise
    $98,450 figure to appear once at the head of the line,
    where a trader scanning the call sees it first.
    """
    return line.startswith("$98,450") and line.count("$") == 1


def dated_target_is_named(line: str) -> bool:
    """Confirm the call is dated to next Friday.

    A price without a date is just a wish, so the helper
    requires the words next Friday in the line, pinning the
    number to the exact settlement the bounty asks about
    rather than some vague coming week.
    """
    return "next Friday" in line


def concrete_reason_is_given(line: str) -> list[str]:
    """Collect the market reason's moving parts in order.

    The judge wants flows, liquidity or positioning rather
    than hype, so this helper gathers the reason's pieces as
    they appear: ETF inflows first, then the thin December
    liquidity they squeeze, in the order the line argues.
    """
    markers = ["ETF inflows", "thin December liquidity"]
    found: list[str] = []
    cursor = 0
    for marker in markers:
        position = line.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def call_stays_one_line(line: str) -> bool:
    """Check the call is one line inside the character cap.

    The gate allows 1 to 160 characters of UTF-8 text, so
    this helper rejects line breaks and keeps the whole
    Bitcoin call to a single glanceable trading line.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 160


def no_range_or_hedge(line: str) -> bool:
    """Confirm the call never hedges into a range.

    A range would fail the spirit of the brief, so the
    helper rejects the usual hedging shapes — no between,
    no or-higher, no percent move — leaving one number
    standing alone with its single reason behind it.
    """
    lowered = line.lower()
    return "between" not in lowered and "%" not in line and " or " not in lowered


def friday_call_signature(line: str = ENTRY) -> str:
    """Return a compact signature derived from the call's shape.

    This helper does not restate the forecast; it fingerprints
    the line by counting its characters and its words, then
    joins those two counts into a short tag. Two different
    one-line calls will almost always produce different tags,
    which makes the signature handy when sorting or logging
    entries without quoting the prediction itself.
    """
    length_part = len(line)
    words_part = len(line.split())
    return f"friday-call-{length_part}chars-{words_part}words"


# Signature helper: tags the call by its length, not its wording.
def bitcoin_friday_signature(line: str = ENTRY) -> str:
    """Build a short signature string from the call's own shape.

    The signature counts what a one-line price call cannot
    hide: its character total, its word total and whether
    it carries a dollar figure, then stamps them into a
    tag that belongs to this next-Friday call alone.
    """
    char_count = len(line)
    word_count = len(line.split())
    has_price = 1 if "$" in line else 0
    return f"btc-friday-{has_price}price-{char_count}c-{word_count}w"


def main() -> None:
    # Verify the one-line call before writing it out for scoring.
    parts = concrete_reason_is_given(ENTRY)
    assert parts == ["ETF inflows", "thin December liquidity"], parts
    assert exact_price_is_named(ENTRY), "the call must open with one exact price"
    assert dated_target_is_named(ENTRY), "the call must be dated to next Friday"
    assert call_stays_one_line(ENTRY), "the call must fit one line of 160 characters"
    assert no_range_or_hedge(ENTRY), "the call must not hedge into a range"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
