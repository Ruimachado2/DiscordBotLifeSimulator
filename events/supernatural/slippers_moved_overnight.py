# The Slippers Move an Inch

EVENT = {
    "id": "super_slippers_moved_overnight",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Slippers Move an Inch",
    "description": (
        "Every night you leave your slippers by the bed, neatly side by side. Every morning they are exactly one inch to the left. "
        "Nothing else in the room has moved. The slippers are, if anything, a bit smug about it.\n\n"
        "It isn't harmful. It's just very specific."
    ),
    "options": [
        {
            "label": "Leave them an inch to the right",
            "description": "Meet the problem halfway.",
            "critical_success": "The slippers go back to the middle, perfectly lined up, and a tiny warm patch appears inside, like a thank-you. You sleep beautifully.",
            "success": "The next morning they are back where you put them. Whatever it was seems satisfied, and the room feels cosy.",
            "mild_success": "They stay put for a night and then shift two inches the other way. You take that as a compromise.",
            "mild_failure": "They move an inch to the left again, and then a polite quarter-inch, as if to prove a point.",
            "failure": "The slippers vanish for a day and return in the shower. They are damp, and the point is not clear.",
            "critical_failure": "In the morning one slipper is on the windowsill, facing the garden. You feel watched, in a very small way.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Set a trap with flour",
            "description": "Footprints don't lie.",
            "critical_success": "The flour shows tiny, neat prints, like a very polite mouse. A note is left in the dust: 'Sorry'. It's very sweet.",
            "success": "You find faint, tidy marks. Whatever it is, it's neat, and you are slightly reassured.",
            "mild_success": "The flour is undisturbed, except for one small smudge. You choose not to think about it.",
            "mild_failure": "The flour gets everywhere, and the slippers are still one inch to the left. You are covered in baking supplies.",
            "failure": "You slip on your own flour trap at 3 a.m. and wake the whole street with a lengthy thump.",
            "critical_failure": "In the flour, there is a small perfect arrow pointing at you. It stays on your mind for weeks.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "super_extra_stair"}]},
                    "success": "Tidy little prints lead from the slippers to the stairs and stop at the one in the middle. Well. Neat.",
                    "failure": "You slip on your own flour and count fourteen stairs on the way down.",
                }
            ],
        },
        {
            "label": "Buy new slippers",
            "description": "Fresh start. Maybe they won't notice.",
            "critical_success": "The new slippers are so soft and bright that nothing at all moves them. You wear them for years.",
            "success": "The new pair stays still, which is a relief, though the old ones sulk in the cupboard.",
            "mild_success": "The new ones hold their place for a week and then drift an inch. At least they were slower.",
            "mild_failure": "The new slippers are exactly the wrong size, and also moved. It is a small double blow.",
            "failure": "Both pairs now move an inch in opposite directions. It looks like a small, passive-aggressive dance.",
            "critical_failure": "In the morning all the slippers in the house have moved an inch, including the guests' shoes, the next-door cat's collar and your keys.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+S"},
        },
        {
            "label": "Ask them nicely what they want",
            "description": "It never hurts to be polite.",
            "critical_success": "You speak softly and in the morning both slippers are warm, and a lovely small breeze passes through. You feel strangely thanked.",
            "success": "You say good night to the slippers. They stay where they are, for the first time in a month.",
            "mild_success": "The slippers move half an inch, a gesture of goodwill, or possibly a shrug.",
            "mild_failure": "No answer, but a floorboard creaks in a way that sounds a little bit sarcastic.",
            "failure": "You feel very silly talking to footwear, and the slippers, rather rudely, move two inches that night.",
            "critical_failure": "The slippers answer, in the morning, by being very neatly turned to face the door. It's clear what they think of you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "super_sock_thief",
                                "option": "leave_a_thank_you_note",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "A tiny note by the bed: 'Just tidying. Yours, the Sock Collector.' You leave the gap for it.",
                    "failure": "A note: 'I liked you better when you said thank you.' The slippers move two inches.",
                }
            ],
        },
    ],
}
