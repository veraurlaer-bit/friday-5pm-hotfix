"""Write the Friday 5 PM hotfix commit line to /output/entry.txt."""

import os

LINE = "Friday 5 PM: revert the deploy that killed checkout before the weekend"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
