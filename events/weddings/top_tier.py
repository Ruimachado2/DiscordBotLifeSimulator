# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_guard_the_icing [weddings/guard_the_icing.py]: stand_to_attention on a win (in 2 days)
# May book:
#   wed_first_anniversary [weddings/first_anniversary.py]: any option except give_it_straight_back on a win (in 12 to 25 days)
# --- End of story links ---

# The Top Tier

EVENT = {
    "id": "wed_top_tier",
    "stages": ["teen", "young_adult"],
    "title": "The Top of the Cake",
    "description": "Because you guarded their cake so well, the newlyweds have asked you to keep the top layer safe until their first anniversary. It smells wonderful.",
    "after": {
        "event": "wed_guard_the_icing",
        "option": "stand_to_attention",
        "outcome": "win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Freeze it properly",
            "description": "Three bags and a label.",
            "critical_success": "You wrap it so perfectly that it could last longer than the marriage, and the couple give you a generous thank-you in an envelope.",
            "success": "Wrapped, labelled and safe. The couple are delighted.",
            "mild_success": "Safe, but it now tastes faintly of peas.",
            "mild_failure": "The bag splits and it sticks to a fish finger.",
            "failure": "The freezer is left open overnight.",
            "critical_failure": "You replace it with a shop one. They notice instantly and you have to buy a better one.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wed_first_anniversary",
                                "option": "thaw_it_with_ceremony",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "You've a name for this now. Wrapped, labelled and safe, and the couple are "
                    "delighted.",
                    "failure": "Even a famous cake keeper can leave the freezer open overnight. You just "
                    "have.",
                }
            ],
        },
        {
            "label": "Just one slice a week",
            "description": "They'll never count.",
            "critical_success": "A month in, it somehow still looks whole. Nobody understands, least of all you.",
            "success": "A clever bit of icing hides the gap. So far, so good.",
            "mild_success": "They'll get a slightly smaller cake and a very good story.",
            "mild_failure": "You're down to half and it's only the first week.",
            "failure": "You give in and finish it in a single evening.",
            "critical_failure": "They drop in to visit it while your mouth is full.",
            "difficulty": "hard",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -15, "stress": 15},
        },
        {
            "label": "Give it straight back",
            "description": "Too much responsibility.",
            "critical_success": "They're so touched by your honesty that they cut it then and there and give you half.",
            "success": "They understand completely. You feel light as air.",
            "mild_success": "They take it back with a small sigh.",
            "mild_failure": "Nobody's in, and you walk round town with a cake all afternoon.",
            "failure": "They're hurt, and say so to several people.",
            "critical_failure": "You trip on their step, holding it.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
    ],
}
