"""Accept a letter joined to the house number (`31B`) as part of the house number (decided by the owner for v0.2.0).

Some golden cards read `31B Cedar St` as house number `31` and unit `B` (`unit_value`). No convention covered that
reading and no parser makes it (report section 9). The owner decided that `31B` reads as the house number, and that the
house number and unit split is accepted too. Both readings are scored as right: this adds one alternative over the
number and the letter, labeled `house_number_value`. The split stays as the primary spans, because an alternative
stands for a single span and the split takes two. The scorer accepts either reading, so the order makes no difference
to any figure.

A card gets the alternative when a `house_number*` span is followed, with nothing between them, by a `unit_value`
span of one letter. A letter written apart (`31 B`) is not touched: the `letter-after-number` convention covers that
case. The rule reads only the gold; no parser is run.

It appends one save per card to the label log (phase `schema`; the log is never rewritten), so export and derive
carry the alternative to the private gold and to the shipped gold:

    uv run python -m tools.golden.number_letter_alt            # dry run: counts per round
    uv run python -m tools.golden.number_letter_alt --confirm  # append the saves; then export and derive every round
"""

from __future__ import annotations

import re
import sys

from tools.label import store

ROUNDS = range(1, 13)
_LETTER = re.compile(r"[A-Za-z]")


def number_letter_alternatives(card: dict) -> list[dict]:
    """The alternatives to add to one card (empty when it has no joined letter, or already accepts this reading)."""
    text = card["text"]
    have = {(a["start"], a["end"]) for a in card.get("alternatives", [])}
    spans = sorted(card["spans"])
    out = []
    for num, nxt in zip(spans, spans[1:], strict=False):
        if not (num[2].startswith("house_number") and nxt[2] == "unit_value" and nxt[0] == num[1]):
            continue
        if not _LETTER.fullmatch(text[nxt[0] : nxt[1]]):
            continue
        start, end = num[0], nxt[1]
        if any(s <= start and end <= e for s, e in have):
            continue
        out.append({"start": start, "end": end, "labels": ["house_number_value"]})
    return out


def main(argv: list[str]) -> None:
    confirm = "--confirm" in argv
    removed = store.removed_ids()
    total = 0
    for n in ROUNDS:
        try:
            cards = [c for c in store.gold_cards(n) if c["labeled"] and c["id"] not in removed]
            latest = store.load_log(n)
        except Exception as e:  # reader errors can quote card text
            sys.exit(f"round {n}: {type(e).__name__}")
        hits = [(c, number_letter_alternatives(c)) for c in cards]
        hits = [(c, alts) for c, alts in hits if alts]
        total += len(hits)
        print(f"round {n}: {len(hits)} cards, {sum(len(a) for _, a in hits)} alternatives")
        if confirm:
            for c, alts in hits:
                rec = latest[c["id"]]
                payload = {k: rec.get(k, d) for k, d in store.CARD_FIELDS.items() if k != "phase"}
                payload["alternatives"] = rec.get("alternatives", []) + alts
                store.save_card(n, c, payload, phase="schema")
    print(f"{total} cards" + ("; saved" if confirm else " (dry run; --confirm saves)"))


if __name__ == "__main__":
    main(sys.argv[1:])
