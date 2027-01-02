# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_ultimatum [affairs/ultimatum.py]: end_it_with_lover, ghost_them on a loss (in 2 days)
# --- End of story links ---

# Caught: the partner finds out about a secret lover

EVENT = {
    "id": "affair_caught",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {
        "partner": ["dating", "married"],
        "lovers": {"min": 1},
        "flags": ["-open_relationship"],
    },
    "weight": 2,
    "title": "Caught",
    "description": (
        "{partner} is holding your phone. On the screen is a message from "
        "{lover}: 'Same time Thursday? 😘'\n\n"
        "{partner} is very calm. Too calm. They have put the kettle on, and "
        "they haven't made you a cup."
    ),
    "options": [
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "'Thursday' is a work thing. The emoji is a work thing.",
            "critical_success": "Your story is so detailed and so dull that {partner} apologises for snooping and makes you a cup of tea after all.",
            "success": "{partner} believes you. Just. You change {lover}'s name in your phone to 'Dentist'.",
            "mild_success": "{partner} decides to believe you, for now, but keeps watching your face very closely.",
            "mild_failure": "{partner} doesn't believe a word, packs a bag and leaves. It's over.",
            "failure": "Your story falls apart at 'the emoji is for spreadsheets'. {partner} leaves you that night.",
            "critical_failure": "Your phone buzzes mid-denial: 'Miss you already 😘'. {partner} leaves, and takes the kettle.",
            "text_variants": [
                {
                    "conditions": {"flags": ["partner_forgave"]},
                    "critical_success": "'Not again,' says {partner}. You produce such a complete and innocent explanation that they apologise for still thinking about last time.",
                    "success": "You've been in this kitchen before, and you've had practice. {partner} believes you, just. You change {lover}'s name in your phone to 'Plumber'.",
                    "mild_failure": "'That's what you said last time,' says {partner}, and leaves you that night.",
                    "failure": "{partner} has kept notes since last time. Your story doesn't match them. They leave you that night.",
                }
            ],
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-L", "stress": 25},
            "failure_sets": {"partner": "single"},
            "money_lost": {"critical_failure": "-XS"},
            "critical_failure_effects": {"happiness": -35},
        },
        {
            "label": "Confess and beg",
            "conduct": "honest",
            "description": "End things with {lover}. Say sorry. Say sorry some more.",
            "critical_success": "Your apology is so honest that {partner} forgives you completely. You end it with every lover that very night, and never look back.",
            "success": "{partner} forgives you, slowly, on the condition that it's over. You end things with every lover you had. 'That's the one and only time,' says {partner}, and means it.",
            "mild_success": "{partner} gives you one last chance. You end every affair, and sleep on the sofa for a month.",
            "mild_failure": "{partner} hears you out, then leaves anyway. Your lover stays, at least.",
            "failure": "{partner} leaves before you finish your first sentence. Your lover stays, at least.",
            "critical_failure": "{partner} leaves, tells everyone you know, and changes the Wi-Fi password on the way out. Your lover stays, mostly for the Wi-Fi.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "+M"},
            "failure_effects": {"happiness": "-L"},
            "sets": {"lovers": 0, "flags": ["partner_forgave"]},
            "failure_sets": {"partner": "single"},
            "conditions": {"flags": ["-partner_forgave"]},
        },
        {
            "label": "Suggest an open relationship",
            "description": "It's not cheating if it's allowed, even afterwards.",
            "critical_success": "{partner} takes a long breath and says, actually, they've got someone too. You're in an open relationship and everyone's relieved.",
            "success": "After a very long night, {partner} agrees to an open relationship. With rules. Many rules.",
            "mild_success": "{partner} agrees to an open relationship 'to see how it goes', and starts a spreadsheet.",
            "mild_failure": "{partner} looks at you for a long, long time, then leaves. It's over.",
            "failure": "{partner} laughs, but not in a good way, and leaves you that night.",
            "critical_failure": "{partner} leaves, then sends a group email to the whole family titled 'An open relationship, apparently'.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-L", "stress": 20},
            "sets": {"flags": ["open_relationship"]},
            "failure_sets": {"partner": "single"},
        },
        {
            "label": "Introduce them to each other",
            "description": "Lunch for three. What could go wrong?",
            "critical_success": "{partner} and {lover} hit it off instantly. By dessert they're finishing each other's sentences, and agree to share you. Openly.",
            "success": "Lunch is tense, then fine, then fun. By the bill they've agreed: it's an open relationship now.",
            "mild_success": "Lunch is awkward, but they agree to give the open thing a go, as long as you pay.",
            "mild_failure": "They do get on, brilliantly. They leave together and leave you with the bill. You're on your own now.",
            "failure": "They both throw a drink at you, one each, and leave separately. You're on your own now.",
            "critical_failure": "They get on so well they go into business together: a podcast about you. Both of them are gone, and the podcast is a hit.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S", "money": "-S"},
            "failure_effects": {"happiness": "-L", "social": "-M"},
            "sets": {"flags": ["open_relationship"]},
            "failure_sets": {"partner": "single", "lovers": 0},
        },
    ],
}
