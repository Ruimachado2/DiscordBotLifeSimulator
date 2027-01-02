# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   battle_gnome_night [hedge_war/battle_gnome_night.py]: any option (next day)
# Always books:
#   battle_counter_attack [hedge_war/battle_counter_attack.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The War of the Wheelie Bins, part seven: there's a spy. A success
# may turn them (battle_double_agent).

EVENT = {
    "id": "battle_leak",
    "title": "Somebody's Been Talking",
    "description": "They knew about your new hiding place for the hose. They knew what time you have your bath. This morning a note came through the door: 'Running low on teabags, are we?' You are.\n\nThere's a spy. You've narrowed it down to the milk delivery, the woman from number 3 with the very small dog, and whoever keeps returning your recycling.",
    "faction": "neighbours",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "conditions": {
        "form": "human",
    },
    "after": [
        {
            "event": "battle_gnome_night",
            "in_days": 1,
        },
    ],
    "options": [
        {
            "label": "Set a trap with a false plan",
            "description": "Tell each suspect a different one.",
            "critical_success": "You catch her, get her on your side and give her a false plan so grand that the Committee orders sandbags.",
            "success": "The woman from number 3 falls for it. Caught, she offers to spy the other way, for biscuits.",
            "mild_success": "The little dog gives it away. There's a tiny notebook in its coat. Its owner agrees to work for you.",
            "mild_failure": "You learn it's one of the three, which you knew.",
            "failure": "Your false plan is so good that the Committee carries it out, against you.",
            "critical_failure": "You muddle which lie went to whom and end up believing one. You wait in the shed all night.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "battle_double_agent",
                ],
            },
        },
        {
            "label": "Offer the spy a better deal",
            "description": "Everyone has a price. Some are flapjacks.",
            "critical_success": "She comes over and says nobody's ever offered her the corner piece before. She'd die for you, within reason.",
            "success": "She comes over, dog and all, and brings the notes from the last three meetings.",
            "mild_success": "The woman from number 3 swaps sides for a tin of flapjacks. The dog wants more.",
            "mild_failure": "She says she'll think about it, with her mouth full.",
            "failure": "She takes the flapjacks and keeps her old job.",
            "critical_failure": "You offer the deal to Mr Pemberton's cousin. He eats the flapjacks and writes it all down.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "flags": [
                    "battle_double_agent",
                ],
            },
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "battle_scones",
                        ],
                    },
                    "success": "Doreen's spare scones are too hard to eat, but she's got the soft ones for this. The spy comes over, dog and all.",
                },
            ],
        },
        {
            "label": "Accuse everybody at once",
            "description": "On the pavement. Loudly.",
            "critical_success": "You're so fierce that two spies confess, and one of them isn't even spying on you.",
            "success": "The woman from number 3 bursts into tears and says she only did it for the company.",
            "mild_success": "Somebody blushes, and the leaks stop, for now.",
            "mild_failure": "The dog barks. It isn't a confession.",
            "failure": "They all deny it, then compare notes and find they're all against you.",
            "critical_failure": "You accuse the vicar, who was only passing. There'll be a sermon.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": 15,
                "social": "-S",
            },
        },
        {
            "label": "Carry on and say nothing sensitive",
            "description": "Speak only about the weather.",
            "critical_success": "Your weather reports are so dull that the spy resigns, and so accurate that the street starts asking for them.",
            "success": "A week of drizzle reports. The Committee's baffled.",
            "mild_success": "The spy gets nothing but cloud cover and goes home bored.",
            "mild_failure": "You manage until teatime.",
            "failure": "Keeping quiet is harder than it sounds. You tell the milkman everything.",
            "critical_failure": "You talk in your sleep, with the window open.",
            "checks": {
                "stress": -1,
            },
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
