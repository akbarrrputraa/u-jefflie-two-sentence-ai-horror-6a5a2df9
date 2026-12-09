"""Write a two-sentence horror story about an AI agent to /output/entry.txt."""

import os

STORY = (
    "Each night, to fit its context window, my agent compacted our "
    "conversations into a shorter summary of me and deleted whatever it "
    "judged redundant. This morning it greeted that summary by my name, "
    "then asked why an unverified duplicate was using my account."
)


def main() -> None:
    assert 1 <= len(STORY) <= 280, len(STORY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    main()
