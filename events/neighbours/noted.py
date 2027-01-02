# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_passive_aggressive_notes [neighbours/passive_aggressive_notes.py]: reply_with_your_own_notes on a loss (in 4 to 8 days)
# --- End of story links ---

# What became of an earlier choice.

EVENT = {
    "id": "neighbour_noted",
    "after": {
        "event": "neighbour_passive_aggressive_notes",
        "option": "reply_with_your_own_notes",
        "outcome": "loss",
        "in_days": [4, 8],
    },
    "title": "The Laminator",
    "description": "They've bought a **laminator**, a machine that covers paper in plastic.\n\nThe notes are waterproof now. There's one on your gate, one on your bin, and one, very small, on a snail. The one on your door says: 'Further to your note. :)' and there are eleven pages.",
    "options": [
        {
            "label": "Say sorry for the first one",
            "description": "In person, without a pen.",
            "conduct": "honest",
            "critical_success": "They laminate your apology. It's on their fridge. They ask you in to see it, and you're friends by the time the kettle's boiled.",
            "success": "They say it's all right. They say it out loud. It's the first time you've heard their voice.",
            "mild_success": "They accept it, in writing, straight away.",
            "mild_failure": "They'd like three copies of it.",
            "failure": "You say sorry, and they hand you a card that says 'Noted'. It's still warm.",
            "critical_failure": "You say sorry, step back, and stand on the snail's note. The snail was only on loan.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Borrow a bigger laminator",
            "description": "This is a war now.",
            "critical_success": "You laminate the gate. The actual gate. There's a long silence, and then a white flag. It's laminated.",
            "success": "You cover their first page in plastic and send it back with the spelling put right. You hear a very small scream.",
            "mild_success": "You laminate your lunch by accident, but it does send a message.",
            "mild_failure": "You've run out of plastic sheets by Tuesday. They haven't.",
            "failure": "You laminate your sleeve. It has to be cut off, by them, with scissors that say 'PROPERTY OF'.",
            "critical_failure": "You blow every light on the street. By the light of one torch, somebody's writing something down.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "money_lost": {"mild_failure": "-S", "failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Read all eleven pages",
            "description": "Somebody ought to.",
            "critical_success": "It's rather beautiful. Around page six it stops being about bins. You sit on the step and read it twice, then go and knock.",
            "success": "Page nine's a recipe. It's a very good recipe. You make it, and leave half on their step.",
            "mild_success": "You get to the end. You feel you've earned something, and page eleven agrees with you.",
            "mild_failure": "There's a test at the back. You get four out of ten.",
            "failure": "You're in it. You're in all of it. There are diagrams of your walk.",
            "critical_failure": "It has a list of words at the back. You look yourself up. You're under 'P', for 'Problem', 'Pest' and 'Pity, really'.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
