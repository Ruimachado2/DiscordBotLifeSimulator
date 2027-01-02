# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_incoming_bouquet [weddings/incoming_bouquet.py]: stand_very_still on a win (in 2 to 8 days)
# --- End of story links ---

# Follows wed_incoming_bouquet, when "stand_very_still" went well.

EVENT = {
    "id": "after_wed_incoming_bouquet_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wed_incoming_bouquet",
        "option": "stand_very_still",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Living Statue",
    "description": "The wedding photos have come back, and there you are, **perfectly motionless** while a bouquet hurtles at you. The organiser of the summer fundraiser has seen them.\n\nShe needs a living statue. There's silver paint.",
    "options": [
        {
            "label": "Get painted",
            "description": "Stand on a box and think of nothing.",
            "critical_success": "You don't move for three hours. The crowd can't stop watching and your hat fills up with coins.",
            "success": "A very good statue with a hat full of jingling coins.",
            "mild_success": "You last an hour, with one sneeze.",
            "mild_failure": "A wasp finds you.",
            "failure": "Your leg goes to sleep and takes the rest of you off the box.",
            "critical_failure": "The paint won't come off, and you're silver for a week.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Paint somebody else",
            "description": "You'll direct.",
            "critical_success": "Your statue is a triumph, with your coaching. The fundraiser breaks all records and you're cheered.",
            "success": "A good statue and a happy organiser.",
            "mild_success": "Your statue fidgets, but charmingly.",
            "mild_failure": "Your statue walks off for chips.",
            "failure": "You get more paint on yourself than on them.",
            "critical_failure": "Your statue is allergic to silver, and you're blamed by the whole family watching.",
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Stay still at home",
            "description": "You've discovered you like it.",
            "critical_success": "You sit so calmly for so long that you reach a deep peace and get up feeling brand new.",
            "success": "A restful evening of doing nothing at all.",
            "mild_success": "Nice, until your nose itches.",
            "mild_failure": "You can't stop thinking about the organiser's face.",
            "failure": "You nod off upright and crick your neck.",
            "critical_failure": "Visitors assume something's wrong and call for help.",
            "effects": {"stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
