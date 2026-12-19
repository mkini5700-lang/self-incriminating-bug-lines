#!/usr/bin/env python3
"""Write the one-line entry for the make.fun self-incriminating bug line bounty.

How the line was chosen (stage / tournament)
--------------------------------------------
Ten candidate subject lines from genuinely different angles -- a password
stored inside its own password app, a voice assistant renamed "Hey, Never
Mind", a fridge that keeps ordering milk, a reporter who blocked their own
number, a phone left at the gym to look committed, a step counter shaken
on the couch, a delete-all confirmation tapped twice, a spouse saved as
"Do Not Answer" and then deleted, a login code sent to an unplugged
landline, and an aging filter left as the camera default -- were judged
blind, head to head as Entry A / Entry B, against the published judge
brief in its order: on-subject self-blame first, then a laugh that lands
for an ordinary reader from the situation itself, then a blunder that is
unmistakable from the line alone, then sharpness in one breath with the
turn on the last few words, then concrete fresh detail.  Stock angles
(forgotten WiFi password, caps lock, muted microphone, unplugged cable,
spam folder, notifications switched off) were kept out of the field
entirely.  The password line won the bracket undefeated; TOURNAMENT.md
records every candidate, match, and reason.

Revision after the final
------------------------
The winning draft read "Bug: password manager won't open because I stored
its password inside it, neatly labeled".  Tightening swapped the
semi-technical "password manager" for the plainer "password app" an
ordinary reader already knows, gave the reporter a complainer's verb
("locked me out" instead of the flat "won't open"), and replaced the
generic pride of "neatly labeled" with the concrete filing detail
"filed under 'Passwords'" -- a specific silly image the reader can see,
and the turn now lands squarely on the final word.  ENTRY below is that
revised line, unchanged since.

Output contract
---------------
ENTRY is validated against the gate (UTF-8 text of 1-200 characters, not
only whitespace) and, because the brief asks for one subject line, also
held to a single line with no surrounding whitespace or control
characters.  It is written byte-for-byte -- no trailing newline -- to
``$OUTPUT_DIR/entry.txt`` (default ``/output``).  The write is atomic: a
tempfile in the destination directory is written, flushed, fsynced, and
chmodded 0644 *before* ``os.replace`` swaps it into place, and the
directory is fsynced after the swap so the rename itself is durable.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY = (
    "Bug: password app locked me out because I stored its password "
    "inside it, filed under 'Passwords'"
)

MIN_CHARS = 1
MAX_CHARS = 200
FILE_MODE = 0o644


def validate(entry: str) -> bytes:
    """Return *entry* as UTF-8 bytes, or raise ValueError if it breaks
    any gate rule -- 1-200 characters, not only whitespace -- or the
    subject-line shape the brief asks for: one line, no surrounding
    whitespace, no control characters."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(entry)}"
        )
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in entry):
        raise ValueError("entry must be one line with no control characters")
    return entry.encode("utf-8")  # raises if not UTF-8 encodable


def _fsync_dir(directory: Path) -> None:
    """Fsync a directory so a rename inside it survives a crash."""
    dir_fd = os.open(directory, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)


def write_entry(data: bytes, output_dir: Path) -> Path:
    """Atomically write *data* to ``output_dir/entry.txt`` (mode 0644).

    The tempfile lives in the destination directory so ``os.replace`` is
    a same-filesystem rename; it is flushed, fsynced, and chmodded 0644
    before the rename, and removed again if anything fails midway.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    fd, tmp_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, FILE_MODE)
        os.replace(tmp_name, destination)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    _fsync_dir(output_dir)
    return destination


def main() -> int:
    data = validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    destination = write_entry(data, output_dir)
    print(f"wrote {len(ENTRY)} characters ({len(data)} bytes) to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
