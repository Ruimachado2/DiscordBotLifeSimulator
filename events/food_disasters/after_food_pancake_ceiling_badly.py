# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_pancake_ceiling [food_disasters/pancake_ceiling.py]: leave_it_up_as_a_trophy on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows food_pancake_ceiling, when "leave_it_up_as_a_trophy" went badly.

EVENT = {
    "id": "after_food_pancake_ceiling_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "food_pancake_ceiling",
        "option": "leave_it_up_as_a_trophy",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pancake Race",
    "description": "Your trophy pancake came to a sad end, and everyone has heard about it. The organiser of the charity pancake race has put you on the list as **'the one to watch'**, and not in a kind way.",
    "options": [
        {
            "label": "Race for your honour",
            "description": "Run, flip and do not look up.",
            "critical_success": "You flip flawlessly all the way to the line and lift the golden frying pan.",
            "success": "A clean run and a respectable third.",
            "mild_success": "You finish, with most of a pancake.",
            "mild_failure": "You drop it at the first corner.",
            "failure": "You trip over a man dressed as a lemon.",
            "critical_failure": "Your pancake lands on the mayor's hat and stays there.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Be the judge",
            "description": "Sit at the finish and look stern.",
            "critical_success": "Your rulings are so wise that both teams buy you lunch.",
            "success": "A fine morning of fair decisions.",
            "mild_success": "Nobody argues much.",
            "mild_failure": "The person who came second argues all the way home.",
            "failure": "You give it to the wrong person in front of everyone.",
            "critical_failure": "An argument about who crossed the line first turns into a batter fight, and you're the target.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Sell lemon and sugar",
            "description": "Let others do the flipping.",
            "critical_success": "You sell out before the second heat and pocket a handsome sum.",
            "success": "A tidy little profit.",
            "mild_success": "You break even and eat the sugar.",
            "mild_failure": "It rains into the sugar.",
            "failure": "The lemons roll down the course and you pay for the spill.",
            "critical_failure": "A runner goes through your table, taking the takings with him.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
