# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_cricket_ball_soup [freak_accidents/cricket_ball_soup.py]: hold_out_your_hand_and_shout_howzat on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_cricket_ball_soup, when "hold_out_your_hand_and_shout_howzat" went well.

EVENT = {
    "id": "after_freak_cricket_ball_soup",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_cricket_ball_soup",
        "option": "hold_out_your_hand_and_shout_howzat",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Team Is One Short",
    "description": "Your mighty **'Howzat!' over the garden fence** has not been forgotten. A cricketer in grass-stained whites is at the gate. They're one short on Saturday, and yours is the only name anyone suggested.",
    "options": [
        {
            "label": "Play",
            "description": "How hard can fielding be?",
            "critical_success": "You take the winning catch and are carried to the clubhouse, where all the money collected goes to you.",
            "success": "You drop nothing and enjoy an excellent tea.",
            "mild_success": "You stand near the hedge all day and do no harm.",
            "mild_failure": "You're hit for six, repeatedly, by a child.",
            "failure": "You get the captain out by mistake, and then yourself.",
            "critical_failure": "The ball and your thumb meet again, firmly.",
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Umpire instead",
            "description": "Your finger is famous.",
            "critical_success": "Both sides say you're the fairest umpire in decades and buy your supper.",
            "success": "A sound afternoon of nodding and raised fingers.",
            "mild_success": "One dubious decision, soon forgotten.",
            "mild_failure": "You lose count of the balls.",
            "failure": "You give your own side out, twice.",
            "critical_failure": "A disputed call ends with you pelted with teacake.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Do the teas",
            "description": "The real heart of the game.",
            "critical_success": "Your scones are legendary and the collecting tin overflows.",
            "success": "Sandwiches all round and many thanks.",
            "mild_success": "The urn takes an hour, but the cake's good.",
            "mild_failure": "You run out of food early in the game.",
            "failure": "The urn leaks over the score book.",
            "critical_failure": "A six lands in your trifle in front of everyone.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
