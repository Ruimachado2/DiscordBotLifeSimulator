# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   treasure_sofa [treasure_map/sofa.py]: sit_down_and_forget_about_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows treasure_sofa, when "sit_down_and_forget_about_it" went badly.

EVENT = {
    "id": "after_treasure_sofa",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "treasure_sofa",
        "option": "sit_down_and_forget_about_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Sofa Holds a Grudge",
    "description": "Ever since **you tried to just sit down and forget** what was in it, the sofa has not been itself. Today it has swallowed the remote, a slipper and your dignity, and it's creaking as if it's trying to tell you something.",
    "options": [
        {
            "label": "Go in after your things",
            "description": "Up to the shoulder again.",
            "critical_success": "You come out with everything, plus a roll of banknotes from a previous era.",
            "success": "You retrieve the lot and a bonus button.",
            "mild_success": "You save the slipper. The remote is gone.",
            "mild_failure": "The other hand, briefly, slaps yours.",
            "failure": "You get stuck until teatime.",
            "critical_failure": "You come out wearing someone else's glove and without your own shoe or wallet.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Apologise to the furniture",
            "description": "And fluff up the cushions.",
            "critical_success": "It sighs, softens and gives back everything you've lost since spring.",
            "success": "It settles. So do you, very comfortably.",
            "mild_success": "It accepts, but keeps the slipper as a deposit.",
            "mild_failure": "It isn't ready to talk about it.",
            "failure": "It blows dust at you.",
            "critical_failure": "It eats the cushion you were fluffing up, in front of you.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sit on a kitchen chair",
            "description": "Show it you don't need it.",
            "critical_success": "The sofa gets so lonely it begs you back and coughs up your lost coins.",
            "success": "Your posture is superb and the sofa learns its lesson.",
            "mild_success": "It's hard, but you make your point.",
            "mild_failure": "Your bottom goes to sleep.",
            "failure": "The kitchen chair sides with the sofa and wobbles you off.",
            "critical_failure": "Every seat in the house joins in, and you eat standing up with a sore back.",
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
