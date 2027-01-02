# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_goose_refereed_rugby [sports_and_competitions/goose_refereed_rugby.py]: play_on_the_wing_and_stay_out_of_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sport_goose_refereed_rugby, when "play_on_the_wing_and_stay_out_of_it" went well.

EVENT = {
    "id": "after_sport_goose_refereed_rugby_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_goose_refereed_rugby",
        "option": "play_on_the_wing_and_stay_out_of_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Geese v. Humans",
    "description": "The rugby club hasn't forgotten how well you managed on the wing with **a goose refereeing**. The geese have now challenged the club to a match of their own, and you've been asked to turn out again.\n\nThis time the referee is a person, and looks terrified. A tin whistle on a bootlace watches from the other side's bench.",
    "options": [
        {
            "label": "Take the wing again",
            "description": "It worked last time.",
            "critical_success": "You score in the last minute and the geese form a guard of honour. This is almost unheard of.",
            "success": "A tidy game. Both sides hiss and cheer in the right places.",
            "mild_success": "You stay upright and mostly unpecked.",
            "mild_failure": "The geese have worked out who you are and stay very close to you.",
            "failure": "You're chased into the car park with the ball and left there.",
            "critical_failure": "Forty geese answer one honk, and every one of them sits on you.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Referee it instead",
            "description": "Give the poor person a rest.",
            "critical_success": "Your rulings are so fair that the geese bow and the humans carry you off shoulder high.",
            "success": "A firm, calm match. Nobody bites you.",
            "mild_success": "Both sides are equally cross, which counts as a success.",
            "mild_failure": "You blow the whistle once and a goose takes it.",
            "failure": "The geese argue about your offside decision for a very long time, in honks.",
            "critical_failure": "You send off the goose captain. You'll be looking over your shoulder for some time.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Do the half-time oranges",
            "description": "Stay useful, stay safe.",
            "critical_success": "Your oranges are so well received that a goose lays one of its own feathers at your feet.",
            "success": "Everyone's refreshed, and you're thanked by both sides.",
            "mild_success": "The geese take most of the oranges, but leave you the plate.",
            "mild_failure": "You cut the oranges wrong. Which way is wrong, only geese know.",
            "failure": "A goose takes the whole bag and your coat with it.",
            "critical_failure": "You drop the tray on the pitch and the match becomes a brawl about fruit.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "kind",
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
