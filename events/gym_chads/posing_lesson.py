# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_gym_chads_posing_lesson [gym_chads/after_gym_chads_posing_lesson.py]: let_them_oil_you_up on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Gym membership event: the chads teach the character to pose.

EVENT = {
    "id": "gym_chads_posing_lesson",
    "title": "Pose Like You Mean It",
    "description": (
        "Bernadette, who is seventy-one and could crush a melon between her elbows, "
        "claps her hands. \"Right, darling. You've got the strength. Now you need to learn "
        'to *present* it."\n\n'
        "Behind her, the chads have set up a small stage, a tin of oil and a speaker "
        "playing something operatic."
    ),
    "conditions": {"flags": ["item_gym"]},
    "weight": 1.5,
    "options": [
        {
            "label": "Pose with full confidence",
            "description": "Chest out, chin up, no regrets.",
            "critical_success": "Your pose is so magnificent that the whole gym stops to applaud. Someone is crying and someone has fainted, gently.",
            "success": "A proud, powerful pose. The chads roar approval and Winston throws a towel at you in admiration. You feel ten feet tall.",
            "mild_success": "A decent pose. Bernadette says 'nice, but think of a lion', and you think of a mildly annoyed cat.",
            "mild_failure": "Your pose is described as 'somebody opening a stiff jar'. You are encouraged.",
            "failure": "You hold the pose too long. A cramp joins in. The chads lower you gently into a seated position.",
            "critical_failure": "You strike a pose and your shorts give up completely. The chads form a protective wall around you and sing.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
            "sets": {"flags": ["mood_pumped"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_school_photo_day", "option": "pull_a_daring_pose"}
                        ]
                    },
                    "success": "It's the school photo pose, at last with the muscles to back it up. The chads roar approval.",
                    "mild_success": "Bernadette spots an old school-photo habit in your neck and gently irons it out.",
                    "failure": "You go straight into your school photo pose and pull a muscle in your neck.",
                }
            ],
        },
        {
            "label": "Let them oil you up",
            "description": "It's a team effort, apparently.",
            "critical_success": "You gleam like a polished statue and the lights bounce off you. A photographer from the local paper writes 'RADIANT' on a notepad.",
            "success": "You come out glistening and strangely confident. You smell faintly of coconut for a week.",
            "mild_success": "Somewhat shiny. You slide off a bench later, but you feel part of something.",
            "mild_failure": "There's too much oil. You leave a faint trail of coconut across the gym.",
            "failure": "You slip off the stage in front of everyone. They gasp, then applaud your 'recovery'.",
            "critical_failure": "The oil is not for people. It is for machines. Your skin is tingly for days, and the chads are so sorry.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "fitness": "+XS", "money": "-XS"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "critical_failure_effects": {"health": -15, "stress": 20},
        },
        {
            "label": "Ask for a gentler lesson",
            "description": "Maybe just the basics.",
            "critical_success": "Bernadette takes you through the basics so lovingly that you leave posing in your sleep. You have a natural talent, she says, which she's said about only two people.",
            "success": "A calm, patient lesson. You learn the 'front double biceps' and a quiet pride settles in.",
            "mild_success": "You learn one pose. It's the one for 'surprised parrot', but it's yours.",
            "mild_failure": "The basics turn out to be quite advanced. You leave with a better sense of your elbows.",
            "failure": "You can't remember which arm goes where. Bernadette pats your head and says 'you'll get there, pet'.",
            "critical_failure": "You try to do all the poses at once and look like a deckchair falling over. Bernadette hands you a biscuit.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+XS", "stress": "-XS"},
            "failure_effects": {"happiness": "-XS"},
        },
    ],
}
