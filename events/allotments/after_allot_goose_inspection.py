# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_goose_inspection [allotments/goose_inspection.py]: hide_in_the_shed on a loss (in 2 to 8 days)
# May book:
#   then_allot_goose_inspection [allotments/then_allot_goose_inspection.py]: attend_with_your_finest_veg on a win (in 2 to 8 days)
# --- End of story links ---

# Follows allot_goose_inspection, when "hide_in_the_shed" went badly.

EVENT = {
    "id": "after_allot_goose_inspection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "allot_goose_inspection",
        "option": "hide_in_the_shed",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "They Know About the Shed",
    "description": "You **hid in the allotment shed from the cabbage inspectors**, and the geese were not fooled for a moment. A letter ordering you to appear has arrived, written in mud, about 'being away without cabbage'.",
    "options": [
        {
            "label": "Attend with your finest veg",
            "description": "Face the panel, hat in hand",
            "critical_success": "The panel is so moved by your leek that all is forgiven, and you're given a feather of good standing.",
            "success": "They inspect your offering, honk once and tear up the letter.",
            "mild_success": "They accept it, and keep the basket.",
            "mild_failure": "The vegetables are judged 'adequate at best'.",
            "failure": "They eat your vegetables and say you must come back with more.",
            "critical_failure": "Your carrot is found to be shop bought. The honking lasts an hour.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-S",
            },
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-2"},
            },
        },
        {
            "label": "Send a written apology",
            "description": "With a drawing of a cabbage",
            "critical_success": "Your drawing is so lifelike that the geese honk happily and hang it up.",
            "success": "The apology is accepted, with only a mild warning.",
            "mild_success": "It's accepted, though they correct your spelling of 'honk'.",
            "mild_failure": "It comes back pecked.",
            "failure": "The drawing is taken as a rude remark.",
            "critical_failure": "The letter is delivered by hand to the wrong goose, who is now also cross.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "critical_success": {"geese": "+1"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Hide somewhere better",
            "description": "Not the shed, obviously",
            "critical_success": "You hide so well that they give up and declare you a legend. You also find a very nice deckchair.",
            "success": "They search all day and never think of the water butt.",
            "mild_success": "They find you, but too late to be bothered.",
            "mild_failure": "A small one finds you in minutes and calls the others.",
            "failure": "You spend a cold night behind the bean canes.",
            "critical_failure": "There are forty geese around your hiding place, and they've brought a picnic.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "checks": {"fitness": 1},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
    ],
}
