"""
The stolen powers of the witch (engine/witch.py has the rules).

{witch} is one of the recurring cast (data/cast.py). On a very rare card
(events/cast/witch_grimoire.py) a natural 20 steals her powers: the
"witch_powers" flag (a trait in data/traits.py). From then on every poll
has one more option, FROG_OPTION: turn somebody into a frog. Who that is
is picked once per card:
    - someone from the cast the card is about, or
    - anyone else from the cast the character knows, or
    - a passing stranger (STRANGERS) when they know nobody.
A success turns a cast member into a frog for good. A plain failure
bounces the spell back onto the character, and a natural 1 does the same
and sends the powers home to the witch.

In FROG_OPTION, WHO stands for the target's name. Keep it out of the
start of a sentence, because a stranger's starts with a small letter.
"""

from ..types import Option

WITCH = "witch"
WITCH_FLAG = "witch_powers"
FROG_OPTION_KEY = "witch_frog"
WHO = "%WHO%"

STRANGERS = [
    "a traffic warden",
    "a man chewing loudly",
    "a very smug jogger",
    "a queue jumper",
    "a charity collector with a clipboard",
    "a cyclist ringing their bell",
    "a woman playing videos out loud",
    "a self-checkout supervisor",
]

FROG_OPTION: Option = {
    "key": FROG_OPTION_KEY,
    "label": "🐸 Turn %WHO% into a frog",
    "description": "You have the witch's powers. Why solve a problem when it could hop?",
    "critical_success": "One snap of your fingers and there sits %WHO%, small, green and deeply surprised. The trouble hops off with the frog. You've never felt so well rested.",
    "success": "You point, you mutter, and there's a soft pop. Where you last saw %WHO% there's a frog, giving you a long hard look. Problem solved.",
    "mild_success": "It takes three goes and you set a bin on fire, but in the end %WHO% goes green and ribbits. Close enough.",
    "mild_failure": "The spell fizzles. All that happens is that %WHO% gets the hiccups and looks at you very suspiciously.",
    "failure": "The spell bounces off a shop window and comes straight back. The frog is you.",
    "critical_failure": "You say the words backwards. You're a frog, and you hear a distant cackle as the powers fly home to their owner.",
    "checks": {"intelligence": 1},
    "effects": {"happiness": "+M", "stress": "-M", "social": "-XS"},
    "failure_effects": {"stress": "+M", "social": "-S"},
    "high_failure_sets": {"form": "frog"},
    "critical_failure_sets": {"form": "frog", "flags": [f"-{WITCH_FLAG}"]},
}
