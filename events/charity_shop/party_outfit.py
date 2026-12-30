# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_thrift_party_outfit [charity_shop/after_thrift_party_outfit.py]: trust_the_blazer on a loss (in 2 to 8 days)
# --- End of story links ---

# Dressed for Under a Tenner

EVENT = {
    "id": "thrift_party_outfit",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Dressed for Under a Tenner",
    "description": "You've got a party to go to and nothing to wear. The charity shop has one rail of sequins, one of blazers and one of things that defy description.",
    "options": [
        {
            "label": "The sequins",
            "description": "Be seen from space.",
            "critical_success": "You arrive like a glitter ball and are the talk of the year. Someone pays you to wear it at theirs.",
            "success": "You sparkle. People keep asking where you got it.",
            "mild_success": "Lovely, but you shed sequins all over everyone.",
            "mild_failure": "It itches in places you can't scratch in company.",
            "failure": "A seam gives way during the conga.",
            "critical_failure": "Every sequin comes off at once. You go home in a tablecloth.",
            "effects": {"money": "-S", "social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Trust the blazer",
            "description": "Sensible. Possibly too sensible.",
            "critical_success": "In the lining you find a forgotten wad of notes, and you're also mistaken for someone important all night.",
            "success": "Smart, comfortable and complimented twice.",
            "mild_success": "You look like you've come to audit the party.",
            "mild_failure": "The sleeves end at your elbows.",
            "failure": "It smells so strongly of mothballs that you get your own corner.",
            "critical_failure": "The previous owner's ex is at the party and recognises it.",
            "effects": {"social": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Invent something from the odds rail",
            "description": "A curtain, a belt and confidence.",
            "critical_success": "A fashion student begs to copy it. By next week half the town is wearing curtain.",
            "success": "It works. Nobody knows why, but it works.",
            "mild_success": "Bold. Some people are kind about it.",
            "mild_failure": "You're asked whether you came straight from a play.",
            "failure": "The curtain rings are still attached, and jingle.",
            "critical_failure": "Your host recognises her own curtains, donated in a marital dispute.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"happiness": 1},
            "difficulty": "hard",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_window_display",
                                "option": "go_avant_garde",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The same eye that dressed that window dresses you. It works. Nobody knows why, but it works.",
                    "failure": "The window was art. This, apparently, is curtain, and it jingles.",
                }
            ],
        },
    ],
}
