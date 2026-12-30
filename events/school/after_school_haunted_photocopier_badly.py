# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   school_haunted_photocopier [school/haunted_photocopier.py]: sell_the_copies on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows school_haunted_photocopier, when "sell_the_copies" went badly.

EVENT = {
    "id": "after_school_haunted_photocopier_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "school_haunted_photocopier",
        "option": "sell_the_copies",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "One Got Away",
    "description": "Your attempt to **sell pictures of your own face** did not end well, and at least one of them has got loose. It's now on the noticeboard by the front desk, under the words HAVE YOU SEEN THIS PUPIL?\n\nEvery teacher who passes says yes.",
    "options": [
        {
            "label": "Own up to it",
            "description": "Tell the office it's you.",
            "critical_success": "The office is so charmed by your honesty that the poster comes down and you're sent off with the last of the staff biscuits.",
            "success": "They laugh, take it down and let you keep it.",
            "mild_success": "They take it down, but only after photocopying it for the files.",
            "mild_failure": "They believe you, and ask why you're advertising yourself. You have no good answer.",
            "failure": "They don't see the likeness. You have to pull the surprised face for proof, twice.",
            "critical_failure": "The head teacher reads the confession out in assembly as a warning to others.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Draw on it",
            "description": "A moustache and nobody will know.",
            "critical_success": "Your moustache is so good that the poster is moved to the art display with a gold star.",
            "success": "With glasses and a beard it could be anyone. It could be a geography teacher.",
            "mild_success": "Nobody knows it's you, except everyone in your form.",
            "mild_failure": "The moustache suits you, and people keep asking when you'll grow one.",
            "failure": "You're caught mid-beard and handed a cloth and a very long list of desks to clean.",
            "critical_failure": "The pen goes through onto the noticeboard, the wall and your blazer.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Become a mystery",
            "description": "Start a rumour about who it is.",
            "critical_success": "By Friday the Surprised Pupil is a school legend, and people sit with you to swap theories. Yours are the best.",
            "success": "The rumour takes off. You enjoy being consulted.",
            "mild_success": "A few people buy the story. One asks why the legend has your ears.",
            "mild_failure": "The legend grows, and in every version it's still obviously you.",
            "failure": "Someone works it out and the whole bus does the face at you.",
            "critical_failure": "The legend says anyone who looks at the poster turns into you. First years now scream when you walk past.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
