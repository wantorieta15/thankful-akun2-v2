"""Thankful — Akun 2 v2 (reviser rewrite).

Builds the 7-line entry text from its lines and writes it, byte for byte,
to ``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

The entry text itself is frozen: it must stay byte-identical to the
builder's version (274 bytes, sha256
72b08b9842cf3ed21718d86c4d5c23d2ddf81c0f4d557681f13249dbd049aefd).
Only the code around it was restructured here.
"""

import hashlib
import os

# The seven lines of the entry, in order. No trailing newline after the
# last line — the file is exactly these lines joined by "\n".
LINES = (
    "You are still up.",
    "Past midnight, in Pak Darma's garage off Jalan Melati, a lamp hums over a chair with a loose leg.",
    "Forty-seven screws in a chipped mug.",
    "You turn the last one slow. The wobble stops.",
    "The rag smells of oil and rain.",
    "You sit. It holds.",
    "Stay. The light is warm.",
)

EXPECTED_SHA256 = "72b08b9842cf3ed21718d86c4d5c23d2ddf81c0f4d557681f13249dbd049aefd"
EXPECTED_BYTES = 274


def build_entry() -> bytes:
    """Assemble the entry text and return it as UTF-8 bytes."""
    text = "\n".join(LINES)
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(
            "entry length changed: got %d bytes, expected %d"
            % (len(data), EXPECTED_BYTES)
        )
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("entry sha256 mismatch — text must stay byte-identical")
    return data


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def write_entry(path: str, data: bytes) -> None:
    # Direct write (no tempfile/atomic rename): the grader reads entry.txt
    # as another uid, so the file must end up mode 0644.
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


def main() -> None:
    data = build_entry()
    write_entry(output_path(), data)


if __name__ == "__main__":
    main()
