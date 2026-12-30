# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ambition_adventure_made [ambitions/fulfilled_adventure.py]: add_a_shark on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows ambition_adventure_made, when "add_a_shark" went badly.

EVENT = {
    "id": "after_ambition_adventure_made",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ambition_adventure_made",
        "option": "add_a_shark",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["fulfilled_adventure"]},
    "title": "The Shark Question",
    "description": "You added a shark to your tales at the library, and it got you into bother. Now the poster has a sticker across it: **'DOUBTS HAVE BEEN RAISED ABOUT THE SHARK.'**",
    "options": [
        {
            "label": "Own up",
            "description": "There was no shark.",
            "critical_success": "Your confession gets a standing ovation. It turns out people love a fib that's owned up to.",
            "success": "You say sorry, and the town decides it's the sort of thing they'd have done.",
            "mild_success": "They accept it, but call you Sharky for a while.",
            "mild_failure": "They now doubt everything else you told them as well.",
            "failure": "The shark's supporters are furious. It has supporters.",
            "critical_failure": "Your apology is so long that the urn boils dry and cracks.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Produce a tooth",
            "description": "The back of the kitchen drawer will provide.",
            "critical_success": "The tooth is examined and declared 'from something', which is all anyone needs. You're paid for a second talk.",
            "success": "They pass it round in silence. Doubts withdrawn.",
            "mild_success": "Most are convinced. One man keeps the tooth.",
            "mild_failure": "It's plainly a clothes peg.",
            "failure": "A dentist in the third row knows exactly whose it is.",
            "critical_failure": "It's a tooth from the dragon tax office, and they want it back with a fee.",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go and find a shark",
            "description": "A day trip with a purpose.",
            "critical_success": "You see a fin off the end of the pier, get a photo and are never doubted again.",
            "success": "You find a very small dogfish, which is a shark, and you have the paperwork.",
            "mild_success": "A bracing day out. You see something that could be a shark, or a carrier bag.",
            "mild_failure": "You see nothing and buy a lot of chips.",
            "failure": "You're sick over the side of a pedalo.",
            "critical_failure": "The pedalo drifts off and the coastguard wants a word, and a payment.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
