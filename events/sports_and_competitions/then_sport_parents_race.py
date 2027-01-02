# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sport_parents_race [sports_and_competitions/after_sport_parents_race.py]: run_the_last_leg on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_sport_parents_race, when "run_the_last_leg" went badly.

EVENT = {
    "id": "then_sport_parents_race",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sport_parents_race",
        "option": "run_the_last_leg",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Re-enactment",
    "description": "**Your last run in the village relay did not go well.** The top class has since made it into a short play, and the headteacher would love you to come to the opening night.",
    "options": [
        {
            "label": "Go, and be nice about it",
            "key": "attend_with_good_grace",
            "description": "Front row, looking brave",
            "critical_success": "You laugh the loudest, take a bow at the end and the whole hall decides you're marvellous.",
            "success": "It's sweet, really. You clap warmly.",
            "mild_success": "You smile throughout, mostly with your teeth.",
            "mild_failure": "The child playing you is very, very slow.",
            "failure": "Your part is played by three children, for length.",
            "critical_failure": "You're hauled on stage to do it again, and you do it again exactly.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Offer to direct",
            "description": "Fix the ending",
            "critical_success": "Your new ending is a triumph, the town weeps and you get a bouquet of crepe paper.",
            "success": "In this version you finish a heroic second.",
            "mild_success": "You get one line changed.",
            "mild_failure": "The actors stop working because of your changes.",
            "failure": "The new ending runs twenty minutes and a parent dozes off.",
            "critical_failure": "The scenery falls on the finale, and the head sends you the bill for the cardboard.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Go for a training run",
            "description": "Never again, you say",
            "critical_success": "You're out every evening, lighter on your feet than you've been in years, and somebody calls you 'sporty' without being asked.",
            "success": "A good steady run. Your legs are doing what you tell them.",
            "mild_success": "You jog to the postbox and back with dignity.",
            "mild_failure": "You meet the whole cast on your route.",
            "failure": "You get a pain in your side at the first corner.",
            "critical_failure": "You end up in a hedge, and the school's nature walk finds you.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
        },
    ],
}
