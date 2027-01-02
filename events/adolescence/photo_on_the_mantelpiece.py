# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_school_photo_day [adolescence/school_photo_day.py]: any option except do_a_normal_smile, hide_in_the_toilets (in 50 to 130 days); do_a_normal_smile on high failure or mild failure or mild success or high success or extreme success (in 50 to 130 days)
# --- End of story links ---

# The Photo on the Mantelpiece
# School Photo Day, still on display years later.

EVENT = {
    "id": "rebel_photo_on_the_mantelpiece",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": [
        # Not its natural 1: that photo is of somebody else.
        {
            "event": "rebel_school_photo_day",
            "option": "do_a_normal_smile",
            "outcome": ["win", "mild_failure", "failure"],
            "in_days": [50, 130],
        },
        {"event": "rebel_school_photo_day", "option": "pull_a_daring_pose", "in_days": [50, 130]},
        {
            "event": "rebel_school_photo_day",
            "option": "photobomb_the_group_shot",
            "in_days": [50, 130],
        },
        {
            "event": "rebel_school_photo_day",
            "option": "honk_at_the_photographer",
            "in_days": [50, 130],
        },
    ],
    "title": "The Mantelpiece",
    "description": "Your mum has visitors, you're there too, and so is your school photo, in a bigger frame than you remember, lit by its own little lamp.\n\nEveryone has turned to look at it. Then at you.",
    "options": [
        {
            "label": "Stand by it proudly",
            "description": "That is a face with a story.",
            "critical_success": "You tell the whole story of photo day so well that your mum gets it reprinted for everyone present.",
            "success": "Laughter, warmth and a second slice of cake. It's a good picture, honestly.",
            "mild_success": "They're kind about it, in the soft voice people use for hamsters.",
            "mild_failure": "Mum brings out the rest of the set.",
            "failure": "Someone takes a picture of the photo and shares it with everyone.",
            "critical_failure": "The frame slips as you gesture. You are now the person who broke your own face.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": {
                            "event": "rebel_school_photo_day",
                            "option": "honk_at_the_photographer",
                            "outcome": "win",
                        }
                    },
                    "success": "You explain that a goose gave you that light on purpose, after you honked first. Nobody argues. It is a superb portrait.",
                    "critical_success": "A guest who keeps geese recognises the style at once and asks, in a whisper, if they may honk near it.",
                },
                {
                    "conditions": {
                        "happened": {
                            "event": "rebel_school_photo_day",
                            "option": "photobomb_the_group_shot",
                        }
                    },
                    "success": "It's the whole class, with your face looking huge behind the head teacher. Your mum cut out only you and left everyone else. People are delighted.",
                },
            ],
        },
        {
            "label": "Swap it for a better one",
            "conduct": "shifty",
            "description": "While she's putting the kettle on.",
            "critical_success": "The new one looks so good that your mum assumes it was always there.",
            "success": "A clean swap. The old photo is going somewhere dark and safe.",
            "mild_success": "She notices on Friday, but by then she's used to it.",
            "mild_failure": "She walks in mid-swap and you say you were dusting.",
            "failure": "Both frames fall on the floor in front of the fireplace.",
            "critical_failure": "She finds out and has the original made into a tea towel.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Change the subject",
            "description": "'Has anyone seen this lovely rug?'",
            "critical_success": "The rug talk goes brilliantly and the photo is forgotten for good.",
            "success": "They let it drop.",
            "mild_success": "It drops for a minute, then comes back round with the biscuits.",
            "mild_failure": "Nobody is fooled by the rug.",
            "failure": "Mum calls you by the name she used when the photo was taken.",
            "critical_failure": "You trip on the rug and end up nose to nose with yourself.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
