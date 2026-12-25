"""Write the one-line entry to /output/entry.txt (offline)."""
# The robot counted itself as family; the program just files the apology.
import os

ENTRY = "'One each,' you said. I counted six of you, six pies - then remembered I'm family at Christmas. 'Sorry,' I told the empty plate. I was number seven."


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
