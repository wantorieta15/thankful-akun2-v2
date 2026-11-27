import os

TEXT = """You are still up.
Past midnight, in Pak Darma's garage off Jalan Melati, a lamp hums over a chair with a loose leg.
Forty-seven screws in a chipped mug.
You turn the last one slow. The wobble stops.
The rag smells of oil and rain.
You sit. It holds.
Stay. The light is warm."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
