"""
Tools for people who write stories (stories/*.yaml, see
docs/story_writing_guide.md). Run them from the project folder:

    python -m writer_tools.new_story the_lost_dog   start a draft from the template
    python -m writer_tools.check_story [file...]    check story files, in plain words
    python -m writer_tools.story_map [file...]      draw a story as a diagram, and list gaps
    python -m writer_tools.story_links          rewrite the "Story links" comment on each Python card
    python -m writer_tools.flags [word]             which cards set and need each flag
    python -m writer_tools.flags_doc                rewrite docs/flags/, every flag, one file per concept

    analysis.py     what the tools share: flags, chains, "did you mean" hints
    new_story.py    copies the template into a draft that the game ignores
    check_story.py  reads story files and reports mistakes and warnings
    story_map.py    a Mermaid diagram and branch table for each story
    story_links.py  writes each Python card's comment: what it follows and what it books
    flags.py        searches the flags used by every card
    flags_doc.py    writes docs/flags/: every flag, grouped by concept, with who gives and needs it

The tools load the game "leniently" (events.LENIENT): a mistake in a story
file is reported here instead of stopping the game from loading. Only
these tools turn that on; the game and the pre-commit hooks stay strict.
"""

import io
import os
import sys

os.environ.setdefault("LIFE_SIMULATOR_LENIENT", "1")

# Characters an old Windows code page can't show print as "?" instead of crashing.
if isinstance(sys.stdout, io.TextIOWrapper):
    sys.stdout.reconfigure(errors="replace")
