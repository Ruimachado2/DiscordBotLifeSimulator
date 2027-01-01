# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_gym_chads_spotter [gym_chads/after_gym_chads_spotter.py]: let_winston_spot_you on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Gym membership event: a very large, very kind bodybuilder offers to spot you.

EVENT = {
    "id": "gym_chads_spotter",
    "title": "Spot Me, Bro",
    "description": (
        "You are halfway under a barbell you shouldn't have loaded when a shadow falls across you. "
        "It belongs to Big Winston, a bodybuilder the size of a wardrobe, in a vest that says "
        "SQUAT HAPPENS.\n\n"
        '"Spotter?" he asks, gently. Behind him, three more huge men nod like supportive trees.'
    ),
    "conditions": {"flags": ["item_gym"]},
    "weight": 2,
    "options": [
        {
            "label": "Let Winston spot you",
            "description": "He has big hands and an even bigger heart.",
            "critical_success": "You lift more than you ever have, and Winston cries openly, which sets off the other three. A group hug lifts you off the floor. You are, officially, one of the chads.",
            "success": "Winston hovers like a kind cloud and you lift a personal best. He whispers 'beautiful' every rep, and somehow it helps.",
            "mild_success": "You lift a bit more than usual. Winston narrates the whole thing in a hushed voice, like a nature documentary.",
            "mild_failure": "Winston spots you so closely that his chin rests on your head. It's sweet, but you can't focus.",
            "failure": "Winston gets so emotional about your first rep that he forgets to spot you. You hold the bar for a long, shaky minute until he remembers.",
            "critical_failure": "Winston blinks away a happy tear at exactly the wrong moment. The bar comes down on you with every plate in the gym. He cries for a month.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "gym_chads_aqua_day",
                                "option": "put_them_through_it",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'You taught us to float,' whispers Winston, and you lift a personal best.",
                    "failure": "Winston starts reminiscing about the shallow end, gets emotional and "
                    "forgets to spot you.",
                },
                {
                    "conditions": {"happened": [{"event": "gym_chads_many_hands"}]},
                    "success": "'You trusted us with your sofa,' says Winston, hovering like a kind cloud. You lift a personal best.",
                    "mild_success": "Winston chats about your sofa the whole set. It's distracting, but lovely.",
                    "failure": "Winston asks how the sofa is, gets emotional about it and forgets to spot you.",
                },
            ],
            "deadly": "Spotted by a man with something in his eye",
        },
        {
            "label": "Ask them to teach you a lift",
            "description": "Four huge men, one eager student.",
            "critical_success": "They line up and teach you a perfect deadlift, taking turns to say 'chest up' like a choir. Your form is so good they applaud.",
            "success": "A patient lesson in not hurting yourself. The chads call every correction a 'little tweak, champ'.",
            "mild_success": "You learn something. You also learn the names of all their protein tubs, which you didn't ask for.",
            "mild_failure": "Four coaches shout four different tips at once. You do a squat that is somehow all of them.",
            "failure": "The chads disagree about your grip and spend ten minutes politely arguing over you. You leave with your hands in the wrong place.",
            "critical_failure": "In a joyful burst of teaching, Desmond lifts you up to show you the 'bar path'. You're carried round the gym like a trophy.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"fitness": "+S", "intelligence": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say you're fine, thanks",
            "description": "You can manage your own weights.",
            "critical_success": "You lift it alone, clean and proud, and the chads give you a slow, respectful clap. Winston gives you a thumbs up so large it has its own gravity.",
            "success": "You manage on your own. The chads watch from a respectful distance and look quietly proud of you.",
            "mild_success": "You get through it. Winston stands behind you the whole time with his hands out, just in case, like a nervous parent.",
            "mild_failure": "The bar wobbles and a chad appears silently beside you. Neither of you mentions it.",
            "failure": "You can't get the bar back up. Winston lifts it off you with one finger and says, kindly, 'No shame, mate'. There is shame.",
            "critical_failure": "The bar slips and you end up stuck under it, being comforted by a dozen bodybuilders who sing you a calming song.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
