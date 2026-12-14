import os

# One number, one reason: expiry hedging, not hype, sets the Friday print.
ENTRY = (
    "Bitcoin closes Friday, Dec 18 at $46,850: quarterly options expiry "
    "forces dealer hedging into thin holiday liquidity, pulling spot "
    "toward put strikes below."
)


def entry_text():
    """Return the dated price call with its single market reason."""
    return ENTRY


def main():
    """Write the call to /output/entry.txt for the judge."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
