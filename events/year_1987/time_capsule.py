# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   time_capsule_opened [time_travel/capsule_opened.py]: any option (in 5 to 12 days), if its conditions hold
# --- End of story links ---

# What goes in the capsule comes out at home (time_capsule_opened).

EVENT = {
    "id": "y1987_time_capsule",
    "title": "The Mayor's Time Capsule",
    "place": "year_1987",
    "weight": 3,
    "once": True,
    "description": "The council is burying a time capsule on the green. So far it holds a cassette, a tin of peas and a signed photograph of the mayor.\n\n'It's for the people of the future,' says the mayor, and holds the lid open. 'Anything to add?' A goose is watching from the bandstand.",
    "options": [
        {
            "label": "Put in a letter to yourself",
            "description": "You'd like to hear from you.",
            "critical_success": "You write two pages and make yourself cry. The mayor seals it in wax with a biscuit tin's worth of ceremony.",
            "success": "You write something kind and mildly practical. In it goes, next to the peas.",
            "mild_success": "You run out of things to say, and draw a duck.",
            "mild_failure": "The pen leaks. You've sent yourself a blot. The mayor waves it in regardless.",
            "failure": "You get your own address wrong. It goes in, but goodness knows who for.",
            "critical_failure": "You seal it with your bus pass, your key and one eyebrow hair inside. It's all going in the ground.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put in your phone",
            "description": "Give the diggers something to think about.",
            "critical_success": "It rings as the lid closes. The mayor pretends he didn't hear. It's the best moment of your life.",
            "success": "You slide it under the peas. The people of the future are going to be very confused, and so is the council.",
            "mild_success": "It goes in, on two per cent.",
            "mild_failure": "The mayor thinks it's a mirror and keeps it a while to do his hair, then buries it.",
            "failure": "The mayor asks what it does. You explain for an hour, and he buries it to make you stop.",
            "critical_failure": "It takes a photo as it goes in, with the flash. The mayor falls in after it.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "money": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Leave it to the goose",
            "description": "It clearly has something in mind.",
            "critical_success": "The goose walks up, places a single folded note inside and bows. Nobody dares read it. It nods to you as it goes.",
            "success": "The goose drops in a feather. The mayor calls it 'a touching gesture'. The goose thinks well of you for stepping aside.",
            "mild_success": "The goose looks in, sees peas and leaves it at that.",
            "mild_failure": "The goose takes the peas out.",
            "failure": "The goose gets in. It takes four people to persuade it.",
            "critical_failure": "The goose takes the mayor's chain, and looks at you as if it had been your idea.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
    ],
}
