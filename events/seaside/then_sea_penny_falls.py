# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sea_penny_falls [seaside/after_sea_penny_falls.py]: teach_a_child_your_technique on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_sea_penny_falls, when "teach_a_child_your_technique" went well.

EVENT = {
    "id": "then_sea_penny_falls",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sea_penny_falls",
        "option": "teach_a_child_your_technique",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Professor of the Falls",
    "description": "You **passed your Penny Falls technique on to a child** on the pier. The child has passed it on to others, and a row of small people with pennies is now waiting for you, 'the professor'.",
    "options": [
        {
            "label": "Hold a proper lesson",
            "description": "Chalk not provided",
            "critical_success": "Your pupils have a glorious time, and their grown-ups are so charmed that they buy you a cream tea.",
            "success": "Everyone learns to nudge politely and share.",
            "mild_success": "They listen for a full minute, which is a record.",
            "mild_failure": "One asks why the machine always wins and you have no answer.",
            "failure": "A penny goes up a nose. Not yours.",
            "critical_failure": "The change booth man bans the entire seminar, professor first.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Teach them about saving",
            "description": "A twist in the lesson",
            "critical_success": "They're so taken with it that one gran pays you to come and say it all again to the grandad.",
            "success": "A few pennies go back in pockets. Victory.",
            "mild_success": "They agree wholeheartedly and then have one go.",
            "mild_failure": "They ask what you did with your own money.",
            "failure": "The booth man shouts rude things from his window.",
            "critical_failure": "They vote you the most boring person on the pier.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Retire from teaching",
            "description": "The professor is out",
            "critical_success": "They give you a farewell certificate on the back of a raffle ticket, and you're oddly moved. An ice cream follows.",
            "success": "They accept it and elect a new professor.",
            "mild_success": "They let you go after one last demonstration.",
            "mild_failure": "They follow you along the pier asking why.",
            "failure": "The smallest one looks at you as if you've cancelled summer.",
            "critical_failure": "They chant 'Professor' outside the café until you come out.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
