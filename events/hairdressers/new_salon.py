# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_mirror_reveal [hairdressers/mirror_reveal.py]: say_lovely (in 3 to 6 days)
# --- End of story links ---

# Loyalty

EVENT = {
    "id": "hair_new_salon",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "hair_mirror_reveal",
        "option": "say_lovely",
        "outcome": "any",
        "in_days": [3, 6],
    },
    "title": "Loyalty",
    "description": "After that haircut you called lovely, you quietly tried the new salon across the road. Your old hairdresser is outside their own door, holding a broom and looking right at your hair.",
    "options": [
        {
            "label": "Confess everything",
            "conduct": "honest",
            "description": "It was one time. It meant nothing.",
            "critical_success": "Your honesty melts them. They forgive you, fix it and give you a lifetime discount of pure affection.",
            "success": "They sigh, forgive you and say they'll see you in six weeks.",
            "mild_success": "They forgive you, but your stamp card goes back to nothing.",
            "mild_failure": "They make you stand there while they list your years together.",
            "failure": "They turn their back, very slowly.",
            "critical_failure": "They put your photo in the window. It's captioned 'Traitor' in nice handwriting.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Say it grew like that",
            "conduct": "shifty",
            "description": "Deny everything.",
            "critical_success": "They're so astonished that they write to a hair journal about you. You get a mention.",
            "success": "They look very closely, shrug and decide it's a miracle.",
            "mild_success": "They don't believe you, but choose to.",
            "mild_failure": "They point out the other salon's sticker on your collar.",
            "failure": "They can name the person who cut it from the angle alone.",
            "critical_failure": "They say nothing and just hand you the other salon's loyalty card, which you dropped.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
            "difficulty": "hard",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "hair_hat_weather", "option": "show_it_off", "outcome": "win"}
                        ]
                    },
                    "success": "You've made people believe an even stranger haircut was a style. They accept it.",
                    "failure": "'That's what you said about the last one,' they reply.",
                },
            ],
        },
        {
            "label": "Cross the road",
            "description": "You saw nothing.",
            "critical_success": "A bus passes at the perfect moment. You vanish like a stage magician.",
            "success": "You make it past with your eyes on the pavement.",
            "mild_success": "You make it past, but they sigh loudly enough to follow you.",
            "mild_failure": "There's nowhere to cross, so you study a bin for ages.",
            "failure": "They follow you, still with the broom.",
            "critical_failure": "You walk into the other hairdresser, who greets you by name at the top of their voice.",
            "effects": {"fitness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Drive past, very fast",
            "description": "Sunglasses on. Eyes forward.",
            "critical_success": "You glide by so smoothly that they assume it was somebody glamorous.",
            "success": "You're past before the broom can be raised.",
            "mild_success": "You're past, but you had to go round the block twice to park.",
            "mild_failure": "The traffic lights turn red right outside their door.",
            "failure": "You stall outside their door and they tap on the window with a comb.",
            "critical_failure": "You clip their sign with your wing mirror and have to go in after all.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": -130},
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
        },
    ],
}
