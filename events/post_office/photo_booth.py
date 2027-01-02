# The Photo Booth

EVENT = {
    "id": "post_photo_booth",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Photo Booth",
    "description": "You need a passport photo. The booth in the corner of the post office has a torn curtain, a wobbly stool and a reputation.",
    "options": [
        {
            "label": "Do not smile",
            "description": "As the rules require.",
            "critical_success": "It's the most magnificent photo ever taken. A passing agent offers you money on the spot to use it.",
            "success": "Grim, flat, lit from beneath. Perfectly acceptable.",
            "mild_success": "It's accepted, though you look like you've been found in a shed.",
            "mild_failure": "You blink all four times.",
            "failure": "The booth photographs only your left ear.",
            "critical_failure": "The photo is of somebody else, scowling, and it's now officially you.",
            "effects": {
                "stress": "-XS",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "form": ["vampire"],
                    },
                    "success": "Four flawless pictures of an empty stool. The clerk has seen it before and stamps one.",
                    "failure": "The booth finds nothing to photograph and prints only your left ear, which you weren't aware it could see.",
                },
                {
                    "conditions": {
                        "experiences": ["declared_dead"],
                    },
                    "success": "Grim, flat, lit from beneath. The clerk says it's just right for someone who was deceased.",
                    "failure": "The booth photographs only your left ear. The clerk says that's more than most dead people manage.",
                },
            ],
        },
        {
            "label": "Smile anyway",
            "description": "Rebel.",
            "critical_success": "Your smile is so radiant that the clerk waives every rule and the photo goes up in the window.",
            "success": "They let it through. It's a lovely one.",
            "mild_success": "Rejected once, accepted the second time with fewer teeth showing.",
            "mild_failure": "The clerk holds it up to the queue for a second opinion.",
            "failure": "The flash catches you mid-sneeze, forever.",
            "critical_failure": "The photo gets out and is soon on every noticeboard under the word GLEEFUL.",
            "difficulty": "hard",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_sets": {
                "flags": ["mood_meme"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "form": ["zombie"],
                    },
                    "success": "They let it through. It's a lovely one, and most of you is in it.",
                    "failure": "The flash catches you mid-smile as something drops off.",
                },
            ],
        },
        {
            "label": "Squeeze in with {friend}",
            "description": "A souvenir for the pair of you.",
            "critical_success": "The strip comes out so joyful that you both keep it for life and swear never to be parted.",
            "success": "Four frames of pure nonsense. Treasured.",
            "mild_success": "Mostly {friend}'s elbow.",
            "mild_failure": "The stool collapses under you both.",
            "failure": "The curtain falls down and the queue enjoys the show.",
            "critical_failure": "You jam the booth, are stuck for an hour and have to pay for the damage.",
            "conditions": {
                "flags": ["best_friend"],
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Draw one instead",
            "description": "You've got crayons.",
            "critical_success": "The drawing is accepted as art, framed by the postmistress and bought for a startling sum.",
            "success": "The clerk says it's 'more like you than a photo' and allows it.",
            "mild_success": "Accepted, for a library card only.",
            "mild_failure": "You've given yourself one eye.",
            "failure": "It's sent back with a mark out of ten.",
            "critical_failure": "It's accepted, and now you have to look like it at every border.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
    ],
}
