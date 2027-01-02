# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_lost_property_glove [alien_abduction/alien_lost_property_glove.py]: take_it_home on high failure (in 2 to 6 days)
# --- End of story links ---

# Follows the bad end of taking the glove home (alien_lost_property_glove): who wrote 'THEY SAW YOU'?

EVENT = {
    "id": "alien_glove_note_writer",
    "title": "Who Saw You?",
    "description": "It's about the glove. You took it home, and then there was that nasty little note: 'THEY SAW YOU.' Today the person who wrote it is waiting on the wall across the road, a small figure in a large scarf with one cold-looking hand. The left one.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "alien_lost_property_glove",
        "outcome": "failure",
        "in_days": [2, 6],
        "option": "take_it_home",
    },
    "options": [
        {
            "label": "Give the glove back and say sorry",
            "conduct": "honest",
            "description": "Seven fingers, one apology.",
            "critical_success": "The figure is so touched it knits you a pair to match, with the correct number of fingers. They're the warmest gloves in the galaxy.",
            "success": "It pulls on the glove, sighs happily and forgives you. The note vanishes from your drawer.",
            "mild_success": "It accepts the glove but says it smells of your mantelpiece now.",
            "mild_failure": "It counts the fingers twice before it believes you.",
            "failure": "It takes the glove and leaves another note: 'STILL SAW YOU.'",
            "critical_failure": "You've kept the glove by the radiator and it has shrunk. The wail can be heard two streets away.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Claim it was like that when you found it",
            "description": "Technically a bench is not a home.",
            "critical_success": "It believes you completely, says sorry for the note and pays you a big reward for finding it, in glowing coins. The bank takes them without a word.",
            "success": "It grumbles about benches, takes the glove and goes.",
            "mild_success": "It squints at you for a full minute and takes the glove without a word.",
            "mild_failure": "It produces a photograph. It's you, waving the glove.",
            "failure": "'They saw you,' it says, and points at the sad moon. The moon looks away.",
            "critical_failure": "It follows you for a week, saying 'saw you' every time you pick anything up.",
            "critical_success_effects": {"money": 250},
            "effects": {"money": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Draw the curtains",
            "description": "If you can't see it, it can't see you.",
            "critical_success": "It gets cold, gives up and leaves a thank-you note for 'looking after it'. You keep the note. Nicer than the last one.",
            "success": "It waits until dark, takes the glove through the letterbox and goes.",
            "mild_success": "It waves at you through the gap in the curtains. You don't wave back.",
            "mild_failure": "You can hear it breathing on its cold hand.",
            "failure": "It moves to the wall by the other window.",
            "critical_failure": "It comes down the chimney for the glove, and brings all the soot with it.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
