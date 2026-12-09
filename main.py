"""Writes this entry's text to /output/entry.txt."""

import os

TEXT = "Renamed one variable in 214 files; the variable was 'data', it is now 'data2', and somehow three tests started passing."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

# Entry text is fixed at build time; the program only writes it out.
