"""Entry for the make.fun contest 'What Your Smart Fridge Judges You For at 2 AM'.

Writes the confirmed one-line entry to /output/entry.txt and prints it.
"""

ENTRY = (
    "At 2:19 AM, Jake opened me a fourth time, stared at the mustard "
    "for eleven seconds, and ate a cold tortilla over the sink."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
