import os
from pathlib import Path

# Santa's understudy, named in one breath: a career on call, a legend in the break room.
LINE = (
    "Standby Stan: 40 years harnessed, zero flights, "
    "still tells the break room he almost saved Christmas in '09."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
