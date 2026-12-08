#!/usr/bin/env python3
"""Write one line of advice for someone starting over to /output/entry.txt.

The line: a concrete thing to do today (cook one real meal), spoken kindly,
with the insight that a home begins the first time you feed yourself in it.
Standard library only; writes via a temp file plus os.replace so the
output is never left half-written.
"""

import os
import tempfile

LINE = (
    "Cook one real meal in your new kitchen tonight \u2014 "
    "a home starts the first time you feed yourself in it."
)


def main() -> None:
    # Guard the gate before touching the output: one sentence, 1-120 chars.
    stripped = LINE.strip()
    if not stripped or len(stripped) > 120 or stripped.count(".") > 1:
        raise ValueError("entry line breaks the 1-120 char one-sentence gate")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
