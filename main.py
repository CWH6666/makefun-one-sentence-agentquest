import os

SENTENCE = "Give every 7-day check-in streak a dated, evolving badge that levels up each week you don't break it, and let a missed day be saved once a month by inviting a friend to check in with you."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
