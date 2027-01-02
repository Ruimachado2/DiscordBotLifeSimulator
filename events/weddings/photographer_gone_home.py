# The Photographer Has Gone Home

EVENT = {
    "id": "wed_photographer_gone_home",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Photographer Has Gone Home",
    "description": "Something about a swan. The photographer has left, the light is going, and somebody has put the camera in your hands.",
    "options": [
        {
            "label": "Take charge",
            "description": "Shout 'everyone squeeze in!'",
            "critical_success": "Every face, every hat, not one blink. The couple insist on paying you handsomely.",
            "success": "The pictures are lovely and everybody says so.",
            "mild_success": "Good photos, apart from the groom, who's mostly elbow.",
            "mild_failure": "Your thumb appears in all but three.",
            "failure": "You photograph your own nostril for half an hour.",
            "critical_failure": "You back up to fit them all in, straight off the wall, camera and all.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "family_group_photo",
                                "option": "take_charge_of_the_camera",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After Auntie Maureen's family portrait, this is easy. The pictures are lovely and everybody says so.",
                    "failure": "You managed all thirty of your own relatives, but here you photograph your own nostril for half an hour.",
                },
            ],
        },
        {
            "label": "Go artistic",
            "description": "Feet. Teacups. A lone shoe.",
            "critical_success": "A gallery wants the shoe. You've never felt so alive.",
            "success": "The couple call them 'brave' and mean it nicely.",
            "mild_success": "They like the teacups. They do ask where the people are.",
            "mild_failure": "Forty photos of one napkin.",
            "failure": "The bride's mother scrolls through them in total silence.",
            "critical_failure": "Not a single human face. You're never forgiven.",
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"social": "-M"},
            "critical_success_sets": {"flags": ["mood_inspired"]},
        },
        {
            "label": "Hand it to a child",
            "description": "Give someone else the job.",
            "critical_success": "The child is a genius. You take the credit and feel marvellous about it.",
            "success": "Charming, wonky and everyone adores them.",
            "mild_success": "Mostly knees, but happy knees.",
            "mild_failure": "The child takes lots and lots of photos of a worm.",
            "failure": "The child drops the camera in the punch.",
            "critical_failure": "The child sells the camera and you have to replace it.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
        },
        {
            "label": "Let Pib take them",
            "description": "He's tiny. He can get anywhere.",
            "critical_success": "Pib gets angles no human could. The album is the talk of the town, and he's quietly thrilled.",
            "success": "Lovely pictures, and only two have horns in.",
            "mild_success": "Most are fine. Every guest has been given bunny ears.",
            "mild_failure": "Forty photographs up forty noses.",
            "failure": "He swaps the groom's head for a ham in every shot.",
            "critical_failure": "He sells the pictures to a cheese advert and you get the letter.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "conditions": {
                "flags": [
                    "demon_haunting",
                ],
            },
        },
    ],
}
