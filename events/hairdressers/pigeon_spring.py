# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_pigeon_upstairs [hairdressers/pigeon_upstairs.py]: let_it_stay_until_spring on a win (in 10 to 20 days)
# May book:
#   hair_pigeon_rent [hairdressers/pigeon_rent.py]: offer_it_the_hat_stand_instead on a win (in 5 to 14 days)
# --- End of story links ---

# The Pigeon Gives Notice

EVENT = {
    "id": "hair_pigeon_spring",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "The Pigeon Is Moving Out",
    "after": {
        "event": "hair_pigeon_upstairs",
        "option": "let_it_stay_until_spring",
        "outcome": "win",
        "in_days": [10, 20],
    },
    "description": "The pigeon who lived in your hair has decided it's spring, whatever the calendar says. It is packing its twigs and looking at you, as if it wants its deposit back.",
    "options": [
        {
            "label": "Give it a proper send-off",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "hair_tuft_friend",
                                "option": "let_the_grey_one_stay",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The two tufts come out to say goodbye. It's a very proper farewell.",
                    "mild_failure": "You cry, and even the tufts look embarrassed for you.",
                }
            ],
            "description": "Seed cake and a speech.",
            "critical_success": "It circles you twice and drops a gold-coloured ring pull at your feet. High honour indeed.",
            "success": "A dignified farewell. You take your hair down and feel strangely light.",
            "mild_success": "It leaves, comes back for one twig, and leaves again.",
            "mild_failure": "You cry, and it looks embarrassed for you.",
            "failure": "It takes the seed cake and stays.",
            "critical_failure": "Its relatives come to the party and want the room.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Wash your hair at once",
            "description": "Before it changes its mind.",
            "critical_success": "Clean, light and glorious. You find a coin in the last of the nest.",
            "success": "It all washes out. You'd forgotten the shape of your own head.",
            "mild_success": "Most of it comes out. One twig is staying.",
            "mild_failure": "The comb goes in and does not come out.",
            "failure": "The pigeon watches from the window, deeply hurt.",
            "critical_failure": "The twigs block the drain and you have to pay a man to fish them out.",
            "effects": {
                "health": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Offer it the hat stand instead",
            "description": "It needn't go far.",
            "critical_success": "It accepts, and you have the politest lodger on the street.",
            "success": "It moves across with dignity. Everybody keeps their own space.",
            "mild_success": "It tries the hat stand by day and your head by night.",
            "mild_failure": "It prefers the best armchair.",
            "failure": "It's insulted and leaves something on your shoulder.",
            "critical_failure": "It moves into the hat you were going to wear.",
            "effects": {
                "happiness": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
