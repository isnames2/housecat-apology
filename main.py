# Sincerely Not Sorry: a housecat's one-line apology.
# Pure stdlib, deterministic: the same line every run.
import os

ENTRY = "Sorry, but I didn't knock it over — the coffee jumped onto your keyboard to escape your terrible typing."

assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write((ENTRY + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
