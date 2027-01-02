# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_ambition_adventure_made [ambitions/after_ambition_adventure_made.py]: add_a_shark on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The great adventure had: telling it (fulfilled_adventure).

EVENT = {
    "id": "ambition_adventure_made",
    "weight": 3,
    "once": True,
    "conditions": {"flags": ["fulfilled_adventure"]},
    "title": "Tales From Elsewhere",
    "description": "The library has put up a poster: **'AN EVENING WITH SOMEONE WHO HAS BEEN PLACES'**. That's you. Forty chairs are out, and the urn is on.",
    "options": [
        {
            "label": "Tell it as it was",
            "description": "The bad bits too.",
            "critical_success": "You could hear a biscuit drop. They collect money for you in a hat, twice.",
            "success": "They love it, and there's a fee in an envelope.",
            "mild_success": "A decent evening. Only the back row sleeps.",
            "mild_failure": "You lose your place somewhere in the middle of a swamp.",
            "failure": "Somebody else has been there and says it wasn't like that.",
            "critical_failure": "The urn blows up during your best bit, and they blame the story.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Add a shark",
            "description": "Or three.",
            "critical_success": "The sharks are a triumph. A man from the radio offers you a series.",
            "success": "They gasp in all the right places.",
            "mild_success": "Two sharks would have been plenty.",
            "mild_failure": "A child asks the shark's name. You hesitate.",
            "failure": "A retired shark expert stands up.",
            "critical_failure": "The story gets out, and the council closes the paddling pool.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+L", "money": "+S"},
            "failure_effects": {"social": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
            "conduct": "shifty",
        },
        {
            "label": "Let them tell theirs",
            "description": "Pass the biscuits round.",
            "critical_success": "It turns out the whole town has been places. It runs till dawn, and you've never felt less alone.",
            "success": "A lovely night, and you barely had to say anything.",
            "mild_success": "Mostly caravans, but nice ones.",
            "mild_failure": "One man does ninety minutes on lay-bys.",
            "failure": "It becomes an argument about maps.",
            "critical_failure": "They vote you off your own evening.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
    ],
}
