import os

# One exact Bitcoin Friday price call with one concrete reason, written to /output/entry.txt.
ENTRY = "Bitcoin closes Friday, Dec 18 at $46,850: quarterly options expiry forces dealer hedging into thin holiday liquidity, pulling spot toward put strikes below."


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
