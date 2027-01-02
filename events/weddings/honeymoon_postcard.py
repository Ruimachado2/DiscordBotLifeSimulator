# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_getaway [weddings/getaway.py]: any option except organise_a_human_tunnel on a win (in 5 to 10 days)
# --- End of story links ---

# Wish You Were Driving

EVENT = {
    "id": "wed_honeymoon_postcard",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Postcard from the Couple",
    "description": "A postcard from the couple you sent off. The honeymoon is lovely, it says, but the way you got them away was lovelier, and could you possibly meet them off the train?",
    "after": [
        {
            "event": "wed_getaway",
            "option": "drive_them_yourself",
            "outcome": "win",
            "in_days": [
                5,
                10,
            ],
        },
        {
            "event": "wed_getaway",
            "option": "push_them_in_a_wheelbarrow",
            "outcome": "win",
            "in_days": [
                5,
                10,
            ],
        },
    ],
    "options": [
        {
            "label": "Meet them in style",
            "description": "Ribbons, cans, the lot.",
            "critical_success": "The whole platform cheers. They've brought you back a present far too good for the job.",
            "success": "A grand homecoming. They insist on paying you for your trouble.",
            "mild_success": "You're slightly late, but the ribbons are appreciated.",
            "mild_failure": "You meet the wrong train and cheer a man with a cello.",
            "failure": "The cans wake a baby, a dog and a stationmaster.",
            "critical_failure": "You drape the ribbons on the wrong couple and they take the chance to leave for good.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
                "success": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Send a taxi",
            "description": "You've done your bit.",
            "critical_success": "The driver is a romantic and won't take a penny. You get all the credit.",
            "success": "They arrive home happy, and think you very thoughtful.",
            "mild_success": "They get home, after a scenic detour you're still paying for.",
            "mild_failure": "The taxi goes to their old address.",
            "failure": "The taxi kept charging while they said goodbye to the sea. The bill is yours.",
            "critical_failure": "The taxi takes them back to the airport.",
            "effects": {
                "social": "+S",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Stick the postcard on the fridge",
            "description": "And do nothing else.",
            "critical_success": "They walk home hand in hand and say it was the best part of the trip. Thanks to you, somehow.",
            "success": "They get home fine. It's a very nice picture of a pier.",
            "mild_success": "They get home fine, and mention the walk once.",
            "mild_failure": "They walk home with four suitcases past your window.",
            "failure": "They tell everyone you abandoned them on a platform.",
            "critical_failure": "They've no keys. They're in your kitchen when you wake.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
    ],
}
