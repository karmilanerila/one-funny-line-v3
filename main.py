"""One Funny Line — V3 entry.

Writes a single original one-liner to ``entry.txt`` inside the output
directory make.fun provides (``MAKEFUN_OUTPUT_DIR`` or ``/output``).

The joke: a GPS that takes a hungry driver's words literally and treats
a drive-through detour as a business expense.
"""

import os
import stat

LINE = (
    "My GPS heard me say I was starving, so it rerouted me through "
    "a drive-through and billed it as a business lunch."
)


def output_dir() -> str:
    """Return the directory the grader expects the entry file in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 200:
        raise ValueError("entry line must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    payload = text.encode("utf-8")
    if len(payload) > 200:
        raise ValueError("entry must fit in 200 bytes")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no tempfile): the collector runs as another user,
    # so the file must be world-readable from the moment it exists.
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
