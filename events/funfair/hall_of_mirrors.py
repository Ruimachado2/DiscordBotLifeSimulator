# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fair_hall_of_mirrors [funfair/after_fair_hall_of_mirrors.py]: find_the_trick on a loss (in 2 to 8 days)
#   after_fair_hall_of_mirrors_well [funfair/after_fair_hall_of_mirrors_well.py]: find_the_trick on a win (in 2 to 8 days)
# --- End of story links ---

# The Mirror That Waves First

EVENT = {
    "id": "fair_hall_of_mirrors",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Mirror That Waves First",
    "description": (
        "In the hall of mirrors you are short and wide, then long and thin. In the last one "
        "you look perfectly normal, and you wave at yourself slightly before you wave."
    ),
    "options": [
        {
            "label": "Wave back",
            "description": "It's only polite.",
            "critical_success": "Your reflection passes you a good piece of advice about your posture. You've never stood so well.",
            "success": "You and your reflection part on friendly terms.",
            "mild_success": "A short, awkward wave on both sides.",
            "mild_failure": "It stops waving and just looks at you, a bit disappointed.",
            "failure": "You're not sure which of you walked out. It bothers you all evening.",
            "critical_failure": "It pulls a face at you in front of a school trip, who assume you started it.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_sets": {"flags": ["mood_paranoid"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_clone_machine",
                                "option": "fight_the_clone_for_your_identity",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You part on friendly terms, which is more than you managed with the clone in the hallway.",
                    "failure": "You're not sure which of you walked out. You've had this trouble with copies before.",
                },
            ],
        },
        {
            "label": "Find the trick",
            "description": "There's always a trick.",
            "critical_success": "You find a secret panel, a biscuit tin of lost change and no explanation whatsoever.",
            "success": "You decide it's a very clever angle and leave feeling sharp.",
            "mild_success": "You have a theory. It only covers most of it.",
            "mild_failure": "You walk into three panes of glass looking for wires.",
            "failure": "There is no trick. You wish you hadn't checked.",
            "critical_failure": "You crack a mirror. The owner adds it to your bill, and you get seven years of bad luck too.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Admire the long one",
            "description": "You've always wanted to be tall.",
            "critical_success": "You stand so long in front of it that you come out half an inch taller. Or you're just happier.",
            "success": "You enjoy being enormous for ten glorious minutes.",
            "mild_success": "A pleasant look, though your ears are a worry.",
            "mild_failure": "You back into the wide one and take it to heart.",
            "failure": "You can't find the exit and see four hundred of yourself getting cross.",
            "critical_failure": "You practise your best pose, unaware the whole queue can watch through the glass.",
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
        },
    ],
}
