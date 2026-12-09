import os
from pathlib import Path

REFACTOR = (
    "Renamed one variable in 214 files; the variable was 'data', it is now "
    "'data2', and somehow three tests started passing."
)


def emit():
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(REFACTOR, encoding="utf-8")


if __name__ == "__main__":
    emit()
