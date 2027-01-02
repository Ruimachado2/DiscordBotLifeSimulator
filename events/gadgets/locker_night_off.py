# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_parcel_locker [gadgets/parcel_locker.py]: sweet_talk_the_locker on a big win (in 2 to 7 days)
# --- End of story links ---

# The Locker's Night Off

EVENT = {
    "id": "tech_locker_night_off",
    "title": "The Locker's Night Off",
    "description": "The parcel locker that talks like a nightclub doorman has sent word. It's never had an evening off, and you're the only one who's been kind to it. Would you mind looking after its doors?",
    "after": {
        "event": "tech_parcel_locker",
        "option": "sweet_talk_the_locker",
        "outcome": "big_win",
        "in_days": [
            2,
            7,
        ],
    },
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Work the doors",
            "description": "Strict but fair.",
            "critical_success": "You're so good that people queue just to be turned away. The delivery firm pays you handsomely.",
            "success": "A smooth shift, and a little envelope for your trouble.",
            "mild_success": "You only let one wrong person have one wrong parcel.",
            "mild_failure": "Nobody takes you seriously without a metal door.",
            "failure": "Locker fourteen jams with your own coat in it.",
            "critical_failure": "You open everything at once. It's a free-for-all, and the missing slippers come out of your pocket.",
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
            },
            "sets": {
                "rep": {
                    "appliances": "+1",
                },
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Take it somewhere nice",
            "description": "It can't walk, but you can push.",
            "critical_success": "You wheel it to the duck pond. It's so happy that it talks in a perfectly ordinary voice for an hour.",
            "success": "It sees the sunset for the first time and goes very quiet.",
            "mild_success": "You get it as far as the end of the road.",
            "mild_failure": "It criticises the ducks' footwear.",
            "failure": "A wheel comes off and you're there till midnight.",
            "critical_failure": "It rolls off down the hill with everyone's parcels in it.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
        },
        {
            "label": "Say you're busy",
            "description": "You have a sofa to attend to.",
            "critical_success": "It understands completely, and has a parcel you forgot about brought to your door.",
            "success": "It says 'fair enough' and finds someone else.",
            "mild_success": "A short, stiff pause, then 'right'.",
            "mild_failure": "Your next parcel takes an extra day.",
            "failure": "You're off the list.",
            "critical_failure": "It tells every locker in the county.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_sets": {
                "rep": {
                    "appliances": "-1",
                },
            },
        },
    ],
}
