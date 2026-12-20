"""Write the one-line sick-day excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, boss \u2014 I sneezed so hard my soul left, "
    "saw my inbox, and filed for sick leave too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    # The judge harness provides /output; fall back to the cwd for local runs.
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
