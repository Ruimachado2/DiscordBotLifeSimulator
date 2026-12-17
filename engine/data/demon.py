"""
The mischievous demon (engine/demon.py has the rules): Pib, a minor
demon of mild inconvenience, moves in when life gets stuck in a rut,
like Spelunky's ghost arriving when you dawdle.

After DAYS_WITHOUT_CHANGE_TO_SUMMON_DEMON (with no big change: a new job, partner,
home, child, pet, form or place, a mutation, a meltdown...), Pib arrives
and the "demon_haunting" flag is set (a trait in data/traits.py). While
he's there:
    - every night he plays one prank from PRANKS (an upkeep line)
    - on some polls (DEMON_OPTION_CHANCE) DEMON_OPTION joins the options:
      let Pib handle it. Big rewards, big disasters
    - money the day's event wins or costs is multiplied by
      DEMON_WIN_MULTIPLIER (or DEMON_LOSS_MULTIPLIER for a loss): he
      loves a gamble
He leaves when the next big change happens (he gets bored), or when a
card in events/demon/ gets rid of him ("-demon_haunting").
"""

from ..types import Changes, Option

DEMON_NAME = "Pib"
DEMON_EMOJI = "😈"
DEMON_FLAG = "demon_haunting"

# Days without a big change before Pib moves in.
DAYS_WITHOUT_CHANGE_TO_SUMMON_DEMON = 25

# The chance a poll offers Pib's option while he's there.
DEMON_OPTION_CHANCE = 0.4

# Money won or lost by the day's event while Pib is there. Losses grow
# less than wins: doubled losses were the biggest cause of deep debt.
DEMON_WIN_MULTIPLIER = 2

DEMON_LOSS_MULTIPLIER = 1.25

# One a night while Pib is there, picked at random: (what he did, changes).
PRANKS: list[tuple[str, Changes]] = [
    ("Pib hid your keys in the freezer", {"stress": 3}),
    ("Pib swapped the sugar and the salt", {"happiness": -2}),
    ("Pib paid a bill with Monopoly money", {"money": -4}),
    ("Pib rearranged the furniture by an inch", {"stress": 2}),
    ("Pib replaced every photo with one of himself", {"happiness": -1, "stress": 1}),
    ("Pib did the washing up (badly, but still)", {"stress": -2}),
    ("Pib left a tenner under your pillow (it's yours)", {"money": 3}),
    ("Pib told your phone's autocorrect a secret", {"social": -2}),
    ("Pib set every alarm clock to 4:13am", {"health": -1, "stress": 2}),
    ("Pib tickled your feet until you laughed", {"happiness": 2}),
]

# The option Pib adds to some polls. Written to fit any event: no {names}.
DEMON_OPTION: Option = {
    "label": "😈 Let Pib handle it",
    "description": "He's very keen. He's rubbing his little hands together.",
    "critical_success": "Pib solves everything with a click of his fingers and a puff of sulphur. It's spectacular. He bows, and the whole thing ends far better than it had any right to.",
    "success": "Pib handles it in the most chaotic way possible, and somehow it works out brilliantly. He looks very pleased with himself.",
    "mild_success": "Pib handles it. Mostly. There's a small fire, but the outcome is good, and he puts the fire out with a sneeze.",
    "mild_failure": "Pib gets distracted halfway through by a moth. What's left is a mess.",
    "failure": "Pib makes it so much worse, then giggles. It's chaos. He doesn't even apologise.",
    "critical_failure": "Pib unleashes something nobody asked for. There's smoke, screaming and a goat. He calls it 'art'.",
    "difficulty": "hard",
    "checks": {"happiness": 1},
    "effects": {"happiness": "+L", "money": "+L", "stress": "-M"},
    "failure_effects": {"stress": "+L", "health": "-M", "money": "-M"},
    "critical_success_effects": {"money": "+XL"},
    "critical_failure_effects": {"stress": "+XL"},
}
