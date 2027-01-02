# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_tech_autocorrect [gadgets/after_tech_autocorrect.py]: let_it_send on a loss (in 2 to 8 days)
#   after_tech_autocorrect_well [gadgets/after_tech_autocorrect_well.py]: let_it_send on a win (in 2 to 8 days)
# --- End of story links ---

# Autocorrect Has Views

EVENT = {
    "id": "tech_autocorrect",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Your Phone Changes Your Words",
    "description": (
        "Your phone has started correcting what you mean rather than what you type. You wrote "
        "'lovely to see you' and it changed it to 'please go'."
    ),
    "options": [
        {
            "label": "Let it send",
            "description": "Maybe it knows best.",
            "critical_success": "Your new honesty is a sensation. People say they've never felt they knew you so well.",
            "success": "It turns out they wanted to go anyway. They're grateful.",
            "mild_success": "A puzzled reply, then a shrug.",
            "mild_failure": "You spend the evening explaining.",
            "failure": "Several people take it very much to heart.",
            "critical_failure": "It replies to everyone you've ever met while you're putting the kettle on.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "tech_wrong_chat", "option": "claim_you_were_hacked"}
                        ]
                    },
                    "success": "It turns out they wanted to go anyway. You don't even have to mention hackers this time.",
                    "failure": "Several people take it very much to heart, and you've already used 'I was hacked'.",
                },
            ],
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Out-spell it",
            "description": "Type so carefully it has no excuse.",
            "critical_success": "You write something so well put that it saves it as a suggestion for other people.",
            "success": "It gives up and leaves your words alone.",
            "mild_success": "It only changes one word, to 'ferret'.",
            "mild_failure": "It waits until you press send to strike.",
            "failure": "You're reduced to thumbs-up pictures.",
            "critical_failure": "You throw the phone down in a temper and the back falls off. It needs mending.",
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Ring them instead",
            "description": "Like in the olden days.",
            "critical_success": "You talk for three hours and put the whole world to rights.",
            "success": "A warm chat. Why don't you do this more?",
            "mild_success": "A short, slightly startled chat.",
            "mild_failure": "They assume someone has died.",
            "failure": "They let it ring and then text you to ask why you rang.",
            "critical_failure": "You ring the wrong number and agree to look after a man's tortoise for a fortnight.",
            "difficulty": "easy",
            "effects": {"social": "+M"},
        },
    ],
}
