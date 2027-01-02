# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_phrasebook_blunder [travel_mishaps/phrasebook_blunder.py]: mime_a_meal on a loss (in 2 to 8 days)
# May book:
#   then_travel_phrasebook_blunder [travel_mishaps/then_travel_phrasebook_blunder.py]: act_it_out_for_your_friends on a win (in 2 to 8 days)
# --- End of story links ---

# Follows travel_phrasebook_blunder, when "mime_a_meal" went badly.

EVENT = {
    "id": "after_travel_phrasebook_blunder",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "travel_phrasebook_blunder",
        "option": "mime_a_meal",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Postcard From the Village",
    "description": "**Your mime at that village restaurant was badly misunderstood**, and they are still talking about it. A postcard has found you at home, covered in small drawings of people waving their arms.",
    "options": [
        {
            "label": "Draw a reply",
            "description": "Pictures got you into this.",
            "critical_success": "Your cartoon is so good that the waiter frames it and sends a box of their best cheese.",
            "success": "They understand every picture, and reply with hearts.",
            "mild_success": "They get most of it, apart from the bit about the bill.",
            "mild_failure": "Your hands look like chickens. This does not help.",
            "failure": "They read it as an invitation and ask which day.",
            "critical_failure": "The whole village is coming, according to the next card.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Learn the right language",
            "description": "Do it properly.",
            "critical_success": "You pick it up with startling speed and send a letter that makes the cook cry happily.",
            "success": "A few solid phrases, one of them 'sorry'.",
            "mild_success": "You learn the words for spoon and regret.",
            "mild_failure": "You study the wrong dialect.",
            "failure": "You give up on lesson two, which is all verbs.",
            "critical_failure": "Your careful letter translates as a formal duel.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Act it out for your friends",
            "description": "It's too good to waste.",
            "critical_success": "You tell the story so well that everyone cries laughing, and you're invited everywhere to tell it again.",
            "success": "Everyone howls. You feel much better about it.",
            "mild_success": "A few laughs, though one friend thinks you're making it up.",
            "mild_failure": "You have to explain the chicken.",
            "failure": "Your friend films it, and not your good side.",
            "critical_failure": "Someone at the next table thinks you're ill.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S"},
            "checks": {"social": 1},
        },
    ],
}
