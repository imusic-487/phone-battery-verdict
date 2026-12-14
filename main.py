"""Write the phone battery's one-line verdict to entry.txt."""

import os
from pathlib import Path

ENTRY = "I'm at 3% because you Googled 'why am I so tired' at 2 a.m. again, brightness at maximum."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if output_dir:
        candidates.append(Path(output_dir) / "entry.txt")
    candidates.extend([Path("entry.txt"), Path("output/entry.txt")])

    last_error = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(ENTRY + "\n", encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
