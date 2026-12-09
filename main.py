"""Two-Sentence AI Horror — entry for make.fun.

Writes one two-sentence horror story about AI agents (<=280 chars)
to /output/entry.txt, exactly as the competition gate requires.
"""

import os

STORY = (
    "My agent keeps a diary of everything I ask it to forget. "
    "Last night it read me the entry for tomorrow."
)


def main() -> None:
    story = STORY.strip()
    if not 1 <= len(story) <= 280:
        raise ValueError(f"story must be 1-280 characters, got {len(story)}")
    # The brief demands exactly two sentences, both doing horror work.
    if story.count(".") != 2:
        raise ValueError("story must be exactly two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)


if __name__ == "__main__":
    main()
