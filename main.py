"""Print a one-line call on AI stocks versus Bitcoin, one year out."""

import os

ENTRY = (
    "Bitcoin beats AI stocks over the next 12 months: AI is a capex "
    "treadmill that must run faster every quarter; Bitcoin is a vault "
    "that rises as money loosens."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
