# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   college_fridge_civilisation [college/fridge_civilisation.py]: become_their_god on a win (in 3 to 9 days)
# --- End of story links ---

# The fridge civilisation that made you its god (college_fridge_civilisation).

EVENT = {
    "id": "college_yoghurt_embassy",
    "title": "Visitors from the Fridge",
    "description": "The yoghurts have sent a group to see you. Since you became their god, they have split in two: half of them say you prefer strawberry, half say milk makes you ill.\n\nThey want you to decide before breakfast.",
    "stages": [
        "young_adult",
    ],
    "once": True,
    "after": {
        "event": "college_fridge_civilisation",
        "option": "become_their_god",
        "outcome": "win",
        "in_days": [
            3,
            9,
        ],
    },
    "options": [
        {
            "label": "Give a wise decision",
            "key": "give_a_wise_ruling",
            "description": "Be the god they deserve.",
            "critical_success": "Your decision is so wise that the cheese parliament stands to clap. They leave you a gift of perfectly ripe cheese.",
            "success": "Peace in the dairy drawer. They bow when the light comes on.",
            "mild_success": "They accept it, muttering. A small shrine to strawberry appears anyway.",
            "mild_failure": "Both sides claim you agreed with them.",
            "failure": "Your decision starts a new fight about what the words mean.",
            "critical_failure": "You say 'I'm not really a god' and the lasagne takes the throne back.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Eat one of each, to be fair",
            "description": "A god should be fair.",
            "critical_success": "Both sides declare it the holiest thing they've ever seen. Also, they were delicious.",
            "success": "Balance is restored. You feel full and important.",
            "mild_success": "Fair, if a bit much for their liking.",
            "mild_failure": "One of them was very out of date. You have a long morning.",
            "failure": "They scatter behind the pickles and won't come out.",
            "critical_failure": "The whole drawer rises against you. Your own cheese goes with them.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "health": "+S",
                "happiness": "+XS",
            },
            "failure_effects": {
                "health": -20,
            },
        },
        {
            "label": "Step down as their god",
            "description": "It's too much for a student.",
            "critical_success": "They hold a lovely retirement service and give you a tiny carved spoon. You feel oddly moved.",
            "success": "They let you go with dignity. No more midnight prayers from the salad drawer.",
            "mild_success": "They accept, but still go quiet when you walk past.",
            "mild_failure": "They won't let you leave, and say so in a note made of peas.",
            "failure": "A rival god is found. It's your flatmate, who is unbearable about it.",
            "critical_failure": "They declare you a demon and hide the milk from you for good.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
}
