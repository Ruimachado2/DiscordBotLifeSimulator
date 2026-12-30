# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_geese_petition [geese/after_geese_petition.py]: proofread_it_properly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_geese_petition, when "proofread_it_properly" went badly.

EVENT = {
    "id": "then_geese_petition",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_geese_petition",
        "option": "proofread_it_properly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Third Draft",
    "description": "Your proofreading of the geese's petition went wrong. A delegation has returned with **a third draft and a very cold stare**, and they intend to watch you this time.",
    "options": [
        {
            "label": "Start again with care",
            "description": "Every page, slowly",
            "critical_success": "You mend every page without changing a single meaning. The geese are so moved that they present you with their finest crust.",
            "success": "A clean copy, delivered by supper. The delegation nods, which from them is high praise.",
            "mild_success": "You mend most of it. They take it away, still watching you.",
            "mild_failure": "Halfway through, you are made to read page one aloud, twice.",
            "failure": "You change a comma and they hold a meeting about it.",
            "critical_failure": "You spill your tea across the whole draft, and they will remember your face.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Hand them a dictionary",
            "description": "Teach a goose to fish",
            "critical_success": "They take to it at once, correct the petition themselves and find three mistakes in a council sign as well.",
            "success": "They look up every word, happily, and leave you alone.",
            "mild_success": "They keep the dictionary and return some of the watching.",
            "mild_failure": "They look up 'bread' and do not get past it.",
            "failure": "The dictionary is eaten from A to F.",
            "critical_failure": "They find a definition of 'apology' and insist on receiving one, at length.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Retire as proofreader",
            "description": "Put the pen down for good",
            "critical_success": "You resign so gracefully that they make you Honorary Reader, a post with no duties at all.",
            "success": "They accept your resignation and strut off to find another victim.",
            "mild_success": "They accept it, after a long, pointed silence.",
            "mild_failure": "They accept the resignation, but send it back with corrections.",
            "failure": "They follow you to the shop to discuss your reasons.",
            "critical_failure": "Forty of them turn up to hear you say it again.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
