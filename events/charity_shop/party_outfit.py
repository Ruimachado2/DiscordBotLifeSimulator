# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_thrift_party_outfit [charity_shop/after_thrift_party_outfit.py]: trust_the_blazer on a loss (in 2 to 8 days)
# --- End of story links ---

# Dressed for Under a Tenner

EVENT = {
    "id": "thrift_party_outfit",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Party Clothes for Under £10",
    "description": "You've got a party to go to and nothing to wear. The charity shop has one rail of sparkly clothes, one of smart jackets and one of things nobody can describe.",
    "options": [
        {
            "label": "The sparkly outfit",
            "key": "the_sequins",
            "description": "Be seen from space.",
            "critical_success": "You arrive shining like a disco ball and everyone talks about you all year. Someone pays you to wear it at their party.",
            "success": "You sparkle. People keep asking where you got it.",
            "mild_success": "Lovely, but you drop sparkles all over everyone.",
            "mild_failure": "It itches in places you can't scratch in company.",
            "failure": "A seam splits during the party dance line.",
            "critical_failure": "Every sequin comes off at once. You go home in a tablecloth.",
            "effects": {"money": "-S", "social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Trust the smart jacket",
            "key": "trust_the_blazer",
            "description": "Sensible. Possibly too sensible.",
            "critical_success": "In the lining you find a forgotten wad of notes, and you're also mistaken for someone important all night.",
            "success": "Smart, comfortable and complimented twice.",
            "mild_success": "You look like you've come to check the party's accounts.",
            "mild_failure": "The sleeves end at your elbows.",
            "failure": "It smells so strongly of old cupboards that you get a corner to yourself.",
            "critical_failure": "The previous owner's ex is at the party and recognises it.",
            "effects": {"social": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Make an outfit from odd things",
            "key": "invent_something_from_the_odds_rail",
            "description": "A curtain, a belt and confidence.",
            "critical_success": "A fashion student begs to copy it. By next week half the town is wearing curtain.",
            "success": "It works. Nobody knows why, but it works.",
            "mild_success": "Bold. Some people are kind about it.",
            "mild_failure": "You're asked whether you came straight from a play.",
            "failure": "The curtain rings are still attached, and jingle.",
            "critical_failure": "Your host recognises her own curtains, which were given away during an argument with her partner.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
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
                    "failure": "The window was art. This, it seems, is just a curtain, and it jingles.",
                }
            ],
        },
    ],
}
