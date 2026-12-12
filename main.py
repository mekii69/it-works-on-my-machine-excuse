"""Write the one-line excuse to /output/entry.txt (make.fun entry)."""

import os

LINE = "It works on my machine — the undocumented env var it needs, CACHE_TTL=never, lives only in my .zshrc, untouched since March."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
