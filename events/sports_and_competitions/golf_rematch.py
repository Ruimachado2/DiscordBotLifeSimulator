# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_crazy_golf_windmill [sports_and_competitions/crazy_golf_windmill.py]: time_the_windmill_perfectly, hit_it_as_hard_as_you_can on a win (in 7 to 18 days)
# --- End of story links ---

EVENT = {
    "id": "sport_golf_rematch",
    "title": "Best of Eighteen",
    "description": "There's a note through the door, in felt tip, with a drawing of a windmill. The ten-year-old from the seafront crazy golf has been practising. They want a rematch, and they have brought a caddie, who is their nan.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": [
        {
            "event": "sport_crazy_golf_windmill",
            "option": "time_the_windmill_perfectly",
            "outcome": "win",
            "in_days": [7, 18],
        },
        {
            "event": "sport_crazy_golf_windmill",
            "option": "hit_it_as_hard_as_you_can",
            "outcome": "win",
            "in_days": [7, 18],
        },
    ],
    "options": [
        {
            "label": "Play them properly",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"happiness": "-M"},
            "critical_failure": "You lose by eleven strokes. The nan takes a photograph of your face.",
            "failure": "They have worked out the windmill. You have not.",
            "mild_failure": "It comes down to the last hole again, and this time the sail is against you.",
            "mild_success": "You win by one. They ask for best of three.",
            "success": "You hold them off. They shake your hand like a very small professional.",
            "critical_success": "Hole in one on the eighteenth. The child retires from the sport, aged ten.",
        },
        {
            "label": "Let them win, convincingly",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "critical_failure": "You miss so badly that they call you a cheat in front of the whole beach.",
            "failure": "They see through it and are deeply insulted.",
            "mild_failure": "Their nan sees through it and raises one eyebrow for the rest of the round.",
            "mild_success": "They win, and are only slightly suspicious.",
            "success": "They win by a stroke and have the best day of their summer.",
            "critical_success": "They win, their nan cries, and you are all having chips together.",
        },
        {
            "label": "Challenge the nan instead",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "The nan played for the county. You go home without your pride or your putter.",
            "failure": "The nan is very good and very quiet about it.",
            "mild_failure": "The nan wins while eating a choc ice.",
            "mild_success": "A tight game. The nan calls you 'not bad'.",
            "success": "You edge past the nan, and the child is stunned into respect.",
            "critical_success": "You and the nan set a course record and swap recipes.",
        },
        {
            "label": "Say your putting days are over",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "The child tells the entire seafront you were scared. There are posters.",
            "failure": "They leave a second note. It just says 'chicken', with a picture.",
            "mild_failure": "They look very small and disappointed on your doorstep.",
            "mild_success": "They accept this, and claim the title.",
            "success": "They accept your retirement with dignity and give you a golf ball to remember them by.",
            "critical_success": "Their nan says that's the wisest thing anyone's said all summer.",
        },
    ],
}
