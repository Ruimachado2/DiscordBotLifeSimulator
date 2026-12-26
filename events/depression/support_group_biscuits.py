# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gp_waiting_room [depression/gp_waiting_room.py]: ask_about_a_support_group on a win (in 10 to 30 days)
# May book:
#   depression_support_group_newcomer [depression/support_group_newcomer.py]: go_and_fetch_them_in on a win (in 10 to 30 days)
# --- End of story links ---

# Your turn on the support group biscuits (gp_waiting_room).

EVENT = {
    "id": "depression_support_group_biscuits",
    "once": True,
    "after": {
        "event": "gp_waiting_room",
        "option": "ask_about_a_support_group",
        "outcome": "win",
        "in_days": [10, 30],
    },
    "title": "Your Turn for Biscuits",
    "description": "The support group you found after that trip to the doctor's has a rule: everyone takes a turn bringing the biscuits. The list has come round to you. There's also someone new on Tuesday, who has been standing outside the hall for ten minutes, looking through the window.",
    "options": [
        {
            "label": "Go and fetch them in",
            "description": "You know that window.",
            "critical_success": "You say the first meeting is the worst one, and they come in. At the end they say they'll be back, because of you.",
            "success": "They come in and sit beside you. Neither of you says much, and that's fine.",
            "mild_success": "They take a biscuit at the door and leave. It's a start.",
            "mild_failure": "They say they're waiting for a bus. There is no bus. You go back in.",
            "failure": "You come on too strong and they hurry off down the road.",
            "critical_failure": "They were from the model railway club, and are very startled to be told it's all right to cry.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "sets": {"gloom": "-4"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Bring proper biscuits",
            "description": "Nothing from the value range.",
            "critical_success": "Chocolate on both sides. There is actual applause in a room that doesn't often do that.",
            "success": "They go down well, and you stay to help stack the chairs.",
            "mild_success": "A decent packet. Someone says 'ooh, the ones with the jam'.",
            "mild_failure": "Everyone brought biscuits this week. There are biscuits for months and yours stay shut.",
            "failure": "You eat most of them on the bus on the way there.",
            "critical_failure": "You drop the tin in the car park and take in a bag of crumbs and an apology.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "sets": {"gloom": "-2"},
        },
        {
            "label": "Skip this one",
            "description": "It's a heavy week.",
            "critical_success": "A card turns up, signed by everyone, saying there's a chair for you whenever.",
            "success": "You have a quiet night in and feel no worse for it.",
            "mild_success": "Someone else brings the biscuits, and texts you a photo of them.",
            "mild_failure": "You spend the evening thinking about the empty plate.",
            "failure": "It's easier to skip the next one too, and you know it.",
            "critical_failure": "You tell them you've got a cold, then meet the group leader in the chemist's looking perfectly well.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
        },
    ],
}
