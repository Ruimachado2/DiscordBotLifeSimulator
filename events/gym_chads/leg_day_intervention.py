# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_gym_chads_leg_day_intervention [gym_chads/after_gym_chads_leg_day_intervention.py]: do_leg_day_right_now on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Gym membership event: the chads stage a kind intervention about skipping leg day.

EVENT = {
    "id": "gym_chads_leg_day_intervention",
    "title": "A Gentle Word About Leg Day",
    "description": (
        "You walk into the gym to find all the chads sitting in a ring of folding chairs. "
        "There's a chair for you in the middle. There's also a plate of flapjacks.\n\n"
        '"We love you," says Winston, wiping an eye. "And we\'ve noticed you\'ve been skipping leg day."'
    ),
    "conditions": {"flags": ["item_gym"], "fitness": {"min": 20}},
    "weight": 1.5,
    "options": [
        {
            "label": "Admit everything",
            "conduct": "honest",
            "description": "It's a safe space. With flapjacks.",
            "critical_success": "You confess and the whole ring weeps. They design you a leg programme on a napkin and cheer when you finish your first squat. Your legs shake, but your heart is huge.",
            "success": "You admit it. The chads lean in with kind faces, and for once squats don't feel like punishment.",
            "mild_success": "You say you hate squats. Desmond holds your hand while you say it. You do three squats afterwards, for him.",
            "mild_failure": "You confess, and they all give you a flapjack for being brave. You eat it and skip leg day anyway.",
            "failure": "You say you've been avoiding it because of 'knees'. Every chad produces a spare knee brace and sets of leg exercises. You go home with a bag.",
            "critical_failure": "You admit you've never done a squat in your life. Winston faints, very gently, and has to be fanned.",
            "checks": {"social": 1},
            "effects": {"fitness": "+M", "stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Do leg day, right now",
            "description": "Prove them all wrong.",
            "critical_success": "You do a full leg session and a dozen bodybuilders chant your name. You walk out like a champion, and then down the stairs like a baby deer who can't walk yet.",
            "success": "You do the whole session. It's awful and wonderful. You can't feel your legs, but the chads can, and they're delighted.",
            "mild_success": "You do half. The chads say 'half is a start' warmly, and you waddle out proudly.",
            "mild_failure": "You do one set and your legs refuse to work. They carry you to a bench, singing something encouraging.",
            "failure": "Your legs give out halfway down a squat and you spend a long moment being a bit stuck. A queue of well-wishers forms.",
            "critical_failure": "You can't stand after the last squat. Four chads carry you home on a mat, with a parade behind you.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+L", "happiness": "+S"},
            "failure_effects": {"health": "-S", "fitness": "-XS"},
        },
        {
            "label": "Run away, laughing",
            "description": "Not today, friends.",
            "critical_success": "You bolt out of the door, laughing, and so do they. Winston waves a flapjack from the window like a farewell flag. The whole street can hear you all laughing.",
            "success": "You make a joke, slip past and escape. The chads laugh warmly and say 'see you tomorrow, champ'.",
            "mild_success": "You escape, though one chad follows you home to give you a leaflet on lunges.",
            "mild_failure": "You make it to the door but they've blocked it with a very big, very friendly group hug.",
            "failure": "You trip over a kettlebell trying to flee. They help you up, dust you off and ask if you'd like to start with calf raises.",
            "critical_failure": "You flee through the wrong door into a yoga class, mid-chant. You join in, because you have to.",
            "checks": {"social": 1},
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "failure_effects": {"social": "-XS", "stress": "+XS"},
        },
    ],
}
