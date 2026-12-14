"""Write one home recipe line: a named dish and its single trick."""

import os

ENTRY = (
    "Cá kho tộ (clay-pot caramel fish on hot rice): take the sugar dry to "
    "dark amber before the fish goes in, so it turns sticky, glossy, "
    "bittersweet and peppery — home, by controlled arson."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
