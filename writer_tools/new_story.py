"""
Start a new story from the template.

    python -m writer_tools.new_story the_lost_dog

This makes stories/_the_lost_dog.yaml. The underscore means it's a draft:
the game ignores it, so a half-finished story can never be played by
accident. Write your cards in it, check it with
python -m writer_tools.check_story, and when it's ready, rename the file
to remove the underscore (stories/the_lost_dog.yaml).
"""

import argparse
import re
import sys
from pathlib import Path

from events import story_files

TEMPLATE = story_files.STORIES_DIR / "_example_story.yaml"
HEADER = """\
# DRAFT: {name}. The game ignores this file while its name starts with _.
# When it's ready, rename it to {name}.yaml (no underscore).
#
# The cards below are an example to change: the story name, the ids, the
# text, everything. Check it often with:
#     python -m writer_tools.check_story stories/_{name}.yaml
# The guide is docs/story_writing_guide.md.
#
"""


def new_story_text(name: str, template: str) -> str:
    """The template with this story's name and a draft's header."""

    lines = template.splitlines(keepends=True)
    start = next(number for number, line in enumerate(lines) if line.startswith("story:"))
    body = "".join(lines[start:])
    # The notes before "story:" are replaced; the story's own name goes in.
    body = re.sub(r"^story: \S+", f"story: {name}", body, count=1)
    return HEADER.format(name=name) + body


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Start a new story from the template.")
    parser.add_argument("name", help="the story's name: lower case letters, digits and underscores")
    args = parser.parse_args(argv)
    name: str = args.name

    if not re.fullmatch(r"[a-z0-9_]+", name) or name.startswith("_"):
        print(
            "The name can only have lower case letters, digits and underscores, e.g. the_lost_dog."
        )
        return 1

    folder: Path = story_files.STORIES_DIR
    draft, live = folder / f"_{name}.yaml", folder / f"{name}.yaml"

    if draft.exists() or live.exists():
        print(f"There is already a story called {name}.")
        return 1

    draft.write_text(new_story_text(name, TEMPLATE.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"Made {draft.relative_to(folder.parent).as_posix()}. Open it and start writing.")
    print("It's a draft the game ignores until you rename it without the underscore.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
