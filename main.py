"""A flustered text to the boss after waking two hours late."""

import os

TEXT_TO_BOSS = (
    "Ms. Patel, I'm so sorry, I just woke up at 10:07, shirt inside out, "
    "keys in the fridge, leaving in two minutes."
)


def send_to_output() -> None:
    assert 90 <= len(TEXT_TO_BOSS) <= 200, "late text should read in one glance"
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "") or "/output"
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT_TO_BOSS)
        handle.write("\n")


if __name__ == "__main__":
    send_to_output()
