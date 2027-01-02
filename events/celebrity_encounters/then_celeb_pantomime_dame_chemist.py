# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_pantomime_dame_chemist [celebrity_encounters/after_celeb_pantomime_dame_chemist.py]: be_the_back_of_the_cow on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_pantomime_dame_chemist, when "be_the_back_of_the_cow" went badly.

EVENT = {
    "id": "then_celeb_pantomime_dame_chemist",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_pantomime_dame_chemist",
        "option": "be_the_back_of_the_cow",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Last Night",
    "description": "Your **turn as the back end of the cow** did not go well. Dame Dolly Bunting won't let you give up: there is one last show, and she wants you in it.",
    "options": [
        {
            "label": "Rehearse till your knees give out",
            "description": "Front and back move as one.",
            "critical_success": "The cow dances like a swan. Dolly cries so much her false eyelashes fall off, and she gives you some of the money.",
            "success": "A perfect night. You're forgiven and loved.",
            "mild_success": "The cow gets through it in one piece.",
            "mild_failure": "You're still a beat behind.",
            "failure": "You're too stiff to bend.",
            "critical_failure": "The cow splits in two again, just as someone on stage says the word 'split'.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask for the front end",
            "description": "A change of perspective.",
            "critical_success": "You are wonderful in front. The crowd shouts for more and Dolly says you were born to do it.",
            "success": "A fine show from the front end.",
            "mild_success": "You see where you're going, mostly into scenery.",
            "mild_failure": "The head is on backwards.",
            "failure": "It's hot in there and you moo at the wrong time.",
            "critical_failure": "The head comes off and a child in row two screams.",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Offer to open and close the curtain",
            "key": "offer_to_work_the_curtain",
            "description": "A job with no mooing.",
            "critical_success": "Your timing is so perfect that Dolly takes you on stage to bow with her.",
            "success": "The curtain goes up and down at just the right moments.",
            "mild_success": "Mostly at the right moments.",
            "mild_failure": "You drop it on the villain.",
            "failure": "The rope burns your hands.",
            "critical_failure": "You bring it down in the middle of her song, and hear about it.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
