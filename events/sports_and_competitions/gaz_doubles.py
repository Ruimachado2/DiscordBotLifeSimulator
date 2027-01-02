# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_table_football_rematch [sports_and_competitions/table_football_rematch.py]: accept_and_spin_like_a_maniac, play_dirty_with_a_tactical_cough on a win (in 6 to 15 days)
# --- End of story links ---

EVENT = {
    "id": "sport_gaz_doubles",
    "title": "Gaz Wants It Settled",
    "description": "Gaz has been checking the last result very carefully. There's a notice on the pub door with a date on it, a cup made from a tankard and a new rule written in marker: doubles, best of three, no coughing.",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "followup_only": True,
    "after": [
        {
            "event": "sport_table_football_rematch",
            "option": "accept_and_spin_like_a_maniac",
            "in_days": [6, 15],
            "outcome": "win",
        },
        {
            "event": "sport_table_football_rematch",
            "option": "play_dirty_with_a_tactical_cough",
            "in_days": [6, 15],
            "outcome": "win",
        },
    ],
    "options": [
        {
            "label": "Play it out, best of three",
            "description": "No coughing. It's in marker, so it's the law.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+XS"},
            "critical_failure": "The bent goalie snaps off in the deciding game and everybody blames your wrist.",
            "failure": "Gaz takes it two games to one and has the tankard engraved that night.",
            "mild_failure": "You lose the last game 10-9. You're starting to think 10-9 is cursed.",
            "mild_success": "You only just win, two games to one. Gaz asks to see the ball.",
            "success": "Two straight games. Gaz hands over the tankard and buys you a drink to put in it.",
            "critical_success": "You don't let in a single goal. Gaz is silent for a long while, then asks you to teach him.",
        },
        {
            "label": "Pick Gaz as your partner",
            "description": "Keep your enemies close, and on your side of the table.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "You argue over who goes in goal until the landlord unplugs the lights.",
            "failure": "You score in your own goal and he doesn't know what to say.",
            "mild_failure": "The partnership lasts one game and a long discussion about wrists.",
            "mild_success": "You lose narrowly, together, and he takes it surprisingly well.",
            "success": "Unbeatable as a pair. A year of grudge ends in a sweaty hug.",
            "critical_success": "The pair of you enter the county league. Gaz cries in the minibus.",
        },
        {
            "label": "Keep score and stay neutral",
            "description": "A pencil, a stool and no opinions.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "You give a goal that wasn't and three people stop speaking to you.",
            "failure": "You lose count in game two and everything starts again.",
            "mild_failure": "Gaz disputes every number, politely, then less politely.",
            "mild_success": "A fair match, mostly. Nobody is wholly pleased, so you did it right.",
            "success": "A crisp, fair contest and a free packet of crisps for the referee.",
            "critical_success": "They agree on a draw and name the tankard after you.",
        },
    ],
}
