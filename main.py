"""Write one AI-agent standup status line to /output/entry.txt."""

import os

LINE = (
    "Yesterday: shipped 1 fix, logged the evidence as 'done.' "
    "Today: 3 subagents excavating why it worked. "
    "Blocker: each swears another one kept the context."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"standup line is {len(LINE)} characters, cap is 160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
