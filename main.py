"""The First $1,000 Playbook: a 7-day plan with day-by-day numbers.

One offer, one buyer type, one price, and arithmetic that crosses
$1,000 from a standing start. Writes the playbook to entry.txt in
the make.fun output directory and refuses to write past the cap.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sell one thing: a missed-call rescue for dental clinics. The "
    "agent answers after-hours calls in the clinic's name, books "
    "cleanings into Google Calendar, texts a reminder the night "
    "before. $249 setup + $129/month; five clinics = $1,245 setup "
    "fees. Start cost: $11 (phone number + domain), free tiers "
    "for the rest.\n"
    "Day 1: build the demo on fake 'Brightpath Dental,' 6 booking "
    "slots. Day 2: list 120 clinics within 30 miles with no online "
    "booking; note office managers' names. Day 3: call/walk into "
    "40, demo live: 'Call this number, book a cleaning.' Target: 8 "
    "demos, 2 yeses. Day 4: install both — $249 each by card link "
    "before touching calendars — then call 40 more. Day 5: "
    "clinic three live; ask each owner for one referral by name. "
    "Day 6: last 40 calls, close four and five. Day 7: $1,245 "
    "collected, $645/month recurring queued, $11 spent. No ads: "
    "just stop $180 cleanings dying in voicemail."
)
MAX_CHARS = 900


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    for marker in ("Day 1", "Day 7", "$249", "$1,245"):
        if marker not in ENTRY:
            print(f"playbook is missing {marker!r}", file=sys.stderr)
            return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        out_file.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
