# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rebel_photo_on_the_mantelpiece [adolescence/photo_on_the_mantelpiece.py]: any option except do_a_normal_smile, hide_in_the_toilets (in 50 to 130 days); do_a_normal_smile on high failure or mild failure or mild success or high success or extreme success (in 50 to 130 days)
# --- End of story links ---

# School Photo Day

EVENT = {
    "id": "rebel_school_photo_day",
    "faction": "geese",
    "stages": ["teen"],
    "title": "School Photo Day",
    "description": (
        "It's School Photo Day. Your mum has done your hair with a wet comb and a worrying look. The photographer is a goose, with a camera and a fake bookcase, and it is honking you forward.\n\n"
        "The photograph will be on the mantelpiece for the next thirty years. No pressure."
    ),
    "options": [
        {
            "label": "Do a normal smile",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_photos_arrive",
                                "option": "draw_on_better_hair",
                                "outcome": "loss",
                            },
                        ],
                    },
                    "success": "A nice, clean photo that needs no felt tip at all. Your gran puts it on the fridge.",
                    "failure": "The flash catches you mid-sneeze. Don't reach for the felt tip. You know how that goes.",
                },
            ],
            "description": "A safe choice. A boring choice. A choice.",
            "critical_success": "It's a perfect school photo. Your relatives frame it, your teachers keep a copy and a stranger asks for your autograph.",
            "success": "A nice, clean photo. Your gran puts it on the fridge and says you look 'so grown up'.",
            "mild_success": "A decent photo, with only one eyebrow higher than the other.",
            "mild_failure": "You blink at the wrong moment. You look like you've just heard something shocking.",
            "failure": "The flash catches you mid-sneeze, which becomes the family photo for ever.",
            "critical_failure": "The goose mixes you up with another child, and a stranger's face is on your mantelpiece for thirty years.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "-S"},
        },
        {
            "label": "Pull a daring pose",
            "description": "Chin up. Eyes sideways. Look like a star.",
            "critical_success": "Your pose is so cool the photographer drops the camera. The picture is on the front of the school's booklet for years.",
            "success": "You look like a magazine model. Your friends cheer and the photographer honks what is clearly 'Are you with an agency?'.",
            "mild_success": "You look more or less cool, apart from the ear. The ear looks nervous.",
            "mild_failure": "You look like you're doing a bad impression of someone doing an impression.",
            "failure": "You pose so hard you pull a muscle in your neck. The picture shows a pupil in pain, but in a very dramatic way.",
            "critical_failure": "The first copy of the photo shows a confused ferret trying to stop a taxi. It's you. It's on the wall.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "failure_effects": {"social": "-M"},
            "effects": {"social": "+M", "happiness": "+M"},
        },
        {
            "label": "Jump into the group photo",
            "key": "photobomb_the_group_shot",
            "description": "Become a legend.",
            "critical_success": "You appear in the group photo as a ghostly shape in the perfect spot and the school buys three hundred copies. You're a hero.",
            "success": "Your jump into the photo is perfect. The teachers pretend not to see, and then buy a copy.",
            "mild_success": "Jumping in works, but you were blurry and the picture is mostly your elbow.",
            "mild_failure": "You jump into the wrong class's photo. They are not impressed and not in your year.",
            "failure": "You jump into the head teacher's photo, and the head teacher, unfortunately, sees.",
            "critical_failure": "You jump into the whole school photo and nobody laughs. The silence lasts for ever.",
            "checks": {"social": 1, "stress": -1},
            "failure_effects": {"stress": "+M"},
            "effects": {"social": "+L", "happiness": "+M"},
        },
        {
            "label": "Hide in the toilets",
            "description": "The best photo is no photo.",
            "critical_success": "You hide so well that the school gives up and posts you a free photo anyway, which you tear up proudly.",
            "success": "You miss the photo. Everyone assumes you were ill, so you get a day of being looked after and a biscuit.",
            "mild_success": "You miss the photo, but they take it again in a fortnight, with your hair even more terrible.",
            "mild_failure": "The toilet has a queue. You meet six new people in it, and one of them is a teacher.",
            "failure": "You're discovered by the photographer, who also needed the toilet.",
            "critical_failure": "You hide in the toilets and get locked in. You miss the photo, lunch and a PE lesson.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Honk at the photographer",
            "description": "Look a goose in the eye and say it first.",
            "critical_success": "Your honk is flawless. The goose weeps, bows and takes the finest portrait this school has ever seen. The whole playground wants to know you.",
            "success": "The goose is deeply impressed. It honks back, gives you the best light and lets you keep the fake bookcase for an afternoon.",
            "mild_success": "The goose accepts your honk, though not your accent. The photo is good, if a little stern.",
            "mild_failure": "You honk something rude by accident. The goose pecks your ankle and takes the picture mid-hop.",
            "failure": "The goose takes it personally and chases you round the hall with the tripod. You are bitten in several places.",
            "critical_failure": "Your honk is the gravest insult known to goosekind. The photographer honks once. Forty geese answer.",
            "checks": {"social": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -25, "stress": 15},
            "deadly": "Insulted a goose on School Photo Day",
        },
    ],
}
