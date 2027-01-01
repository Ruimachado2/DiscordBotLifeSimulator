# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_allot_goose_inspection [allotments/after_allot_goose_inspection.py]: hide_in_the_shed on a loss (in 2 to 8 days)
#   after_allot_goose_inspection_well [allotments/after_allot_goose_inspection_well.py]: hide_in_the_shed on a win (in 2 to 8 days)
# --- End of story links ---

# The Cabbage Inspection

EVENT = {
    "id": "allot_goose_inspection",
    "faction": "geese",
    "title": "The Cabbage Inspection",
    "description": (
        "You are minding an allotment plot for the afternoon when six geese arrive in single file. They work their way along "
        "the cabbages, pausing at each one, and they have now reached the ones in your care."
    ),
    "options": [
        {
            "label": "Present your best cabbage",
            "description": "Stand up straight.",
            "critical_success": "The lead goose bows. Your cabbage is passed with full honours and nothing on your row is touched again.",
            "success": "A satisfied honk. You have passed.",
            "mild_success": "Passed with reservations. They take one outer leaf as a sample.",
            "mild_failure": "They ask to see a second cabbage. You only have the small one.",
            "failure": "The cabbage fails. It is eaten on the spot as unfit for use.",
            "critical_failure": "The whole row is condemned and the geese carry out the sentence together.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "allot_weigh_in", "outcome": "big_win"}]},
                    "success": "The lead goose has heard about show day. A respectful honk, and your cabbage passes.",
                    "failure": "The lead goose has heard about show day and expected far better. The cabbage is eaten on the spot.",
                }
            ],
        },
        {
            "label": "Shoo them off",
            "description": "Wave a rake with confidence.",
            "critical_success": "The geese retreat, impressed despite themselves. The other growers cheer you to the gate.",
            "success": "They leave, slowly, to make clear it was their idea.",
            "mild_success": "Five leave. The sixth stays and watches you for the rest of the day.",
            "mild_failure": "You wave the rake, they honk, you both pretend that settled something.",
            "failure": "The geese chase you three times round the water butts.",
            "critical_failure": "Forty more arrive and see you off the allotments, pecking. They remember your face now.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -20, "stress": 20},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Hide in the shed",
            "conduct": "selfish",
            "description": "Cabbages can look after themselves.",
            "critical_success": "In the dark you find a flask of soup still hot and have the best afternoon in months.",
            "success": "They move on. You emerge with every cabbage intact.",
            "mild_success": "You lose one cabbage and no dignity that anyone saw.",
            "mild_failure": "A goose watches you through the window the entire time.",
            "failure": "They wait outside until it is dark, and then a bit longer.",
            "critical_failure": "One of them was already in the shed.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Show them your rosette",
            "description": "Credentials, held at beak height.",
            "conditions": {"happened": [{"event": "allot_weigh_in", "outcome": "big_win"}]},
            "critical_success": "The geese examine it, form a line and salute. Nobody touches your row all year.",
            "success": "A rosette is a rosette. They honk and move on.",
            "mild_success": "They take the rosette for inspection and return most of it.",
            "mild_failure": "They ask who judged it.",
            "failure": "They decide you are showing off and eat the cabbage.",
            "critical_failure": "The rosette is confiscated by beak and the row with it.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
