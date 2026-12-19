import os

LINE = (
    "At midnight I moved the milk aside twice to check behind it, "
    "as if the fridge were hiding a second, better fridge."
)


def main():
    out = (
        os.environ.get("ENTRY_OUT")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output/entry.txt"
    )
    if os.path.isdir(out):
        out = os.path.join(out, "entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
