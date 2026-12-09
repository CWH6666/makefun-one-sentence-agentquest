import os

SENTENCE = "Give every 7-day check-in streak a dated, evolving badge that levels up each week you don't break it, and let a missed day be saved once a month by inviting a friend to check in with you."

# The scorer only accepts entry.txt of 1-240 characters; refuse to write
# anything outside that range instead of submitting an invalid entry.
if not 1 <= len(SENTENCE) <= 240:
    raise SystemExit("SENTENCE must be 1-240 characters")


def main():
    """Write SENTENCE unchanged to entry.txt in the output directory.

    The sentence, file name and bytes written are part of the judged entry,
    so this function only hardens how the file is produced: it creates the
    output directory (including parents), writes explicit UTF-8 without a
    trailing newline, and surfaces a clear error if the write fails.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(SENTENCE)
    except OSError as exc:
        raise SystemExit(f"failed to write {path}: {exc}") from exc
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
