# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_time_door_marked_1987 [time_travel/after_time_door_marked_1987.py]: go_back_and_listen_at_the_door on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_time_door_marked_1987, when "go_back_and_listen_at_the_door" went badly.

EVENT = {
    "id": "then_time_door_marked_1987",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_time_door_marked_1987",
        "option": "go_back_and_listen_at_the_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Duet Wanted",
    "description": "**Listening out for that door at the Dog and Duck did you no favours**, and the one-finger tune is back. Now it stops after every other line and waits, as if it wants somebody to play the rest.",
    "options": [
        {
            "label": "Answer it on a recorder",
            "description": "The only instrument to hand",
            "critical_success": "Your reply fits perfectly. The pub hears it, roars for more and passes a hat round for you.",
            "success": "You take turns playing bits of the tune until it seems happy.",
            "mild_success": "You get the first answer right and squeak the second.",
            "mild_failure": "It waits politely while you find the holes.",
            "failure": "{landlord} confiscates the recorder.",
            "critical_failure": "Your shrieking solo empties the pub and you're asked to pay for the spilt round.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sing the missing lines",
            "description": "Make up the words",
            "critical_success": "Your words are so good that the whole bar joins in, though they still say they can't hear the synthesiser.",
            "success": "You finish the verse and it gives a little flourish.",
            "mild_success": "You manage by singing 'la'.",
            "mild_failure": "You rhyme 'door' with 'door' four times.",
            "failure": "It stops playing, as if embarrassed for you.",
            "critical_failure": "You're seen singing passionately to nobody, and it's the talk of the town.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Leave the gap silent",
            "description": "It can finish its own song",
            "critical_success": "After a long pause it finishes by itself, beautifully, and you get your first good night's sleep in ages.",
            "success": "It gets bored and drifts off.",
            "mild_success": "It waits, then has a go on its own.",
            "mild_failure": "The silence is somehow louder.",
            "failure": "It plays the same line until you hum.",
            "critical_failure": "It waits all night, one finger hovering, and you lie awake hearing it not play.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
        },
    ],
}
