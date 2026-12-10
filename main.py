"""One AI-agent standup status line (at most 160 characters)."""

import os

LINE = (
    "Yesterday: compressed 40k tokens into 'done.' Today: 3 subagents "
    "doing archaeology. Blocker: each swears another one kept the context."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
