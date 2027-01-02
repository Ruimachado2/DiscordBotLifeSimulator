# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_first_strike [street_war/war_first_strike.py]: stay_out_of_it (next day)
# Always books:
#   war_leak [street_war/war_leak.py]: any option (next day)
# --- End of story links ---

# The Street War, part three, neither side (after war_first_strike, "Stay out
# of it"): the front line runs through the character's garden. Leads to
# war_leak.

EVENT = {
    "id": "war_crossfire",
    "title": "Your Garden Is the Front Line",
    "description": (
        "It turns out the exact line between number 8 and the saucer runs across your "
        "lawn. Today it has a trench, a very polite sign and a small plastic flag that "
        "says 'FRONT'.\n\n"
        "Gnomes fly in from the left. Gentle beams of light come in from the right. "
        "A passing milkman stops, looks at your garden, writes something on his clipboard "
        "and keeps going."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Sell lemonade to both sides",
            "description": "War is thirsty work.",
            "critical_success": "You sell out in twenty minutes. The aliens pay in strange, shiny money that turns out to be real money, sort of.",
            "success": "Both sides queue, politely, and neither argues about the price. You make a tidy profit.",
            "mild_success": "You make a little money, and a few new enemies. They are, however, thirsty ones.",
            "mild_failure": "Both sides complain that the other side's lemonade is better. You're left with a lot of lemons.",
            "failure": "A gnome lands in the jug. A beam lands in the till. The lemonade is ruined.",
            "critical_failure": "Someone tips a bucket of lemonade onto a very important alien. He's sticky, and a diplomat.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Retreat to the shed",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_perpetual_motion",
                                "option": "switch_it_on_properly",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_success": "The shed stays standing. The machine in the corner keeps spinning and attracts a beam or two.",
                },
            ],
            "description": "It has a lock, a deckchair and a radio. What more do you need?",
            "critical_success": "You spend a perfect day in the shed with a flask and a crossword. The war goes on outside, and you aren't in it.",
            "success": "The shed stays standing. Nothing hits you, and you finish a whole novel. A tiny gnome hits the roof once.",
            "mild_success": "The shed stays standing, though it's a bit damp. You're fine, if bored.",
            "mild_failure": "The shed is hit by a gnome, then by a beam. The shed is now briefly in orbit.",
            "failure": "The shed is beamed away, with you in it, then returned. It's two inches to the left.",
            "critical_failure": "The shed is beamed up, filled with microphones and returned. As far as anyone can tell, you have been recorded.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
        {
            "label": "Charge a toll at the garden gate",
            "description": "Everybody wants to cross. Somebody should profit.",
            "critical_success": "Both sides pay, gladly. By evening you have a booth, a barrier and a till full of coins. The tax office will hear about it.",
            "success": "You charge a pound a head, and a pound for a gnome. Both sides pay, since it's quicker than going around.",
            "mild_success": "A few pay. Most go around, through next door's roses. Number 6 isn't impressed.",
            "mild_failure": "Nobody pays and everyone crosses. You spend the afternoon holding a clipboard and looking cross.",
            "failure": "Mr Pemberton reports you to the council for running an unlicensed toll. The council, to your surprise, is quick.",
            "critical_failure": "The aliens pay, in full, in a cloud of glitter. Mr Pemberton reports you for treason, and for glitter.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "failure_sets": {"rep": {"council": "-1"}},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
            "money_gained": {"critical_failure": "+S"},
            "critical_failure_effects": {"social": -35},
        },
        {
            "label": "Fly a white flag (a tea towel)",
            "description": "It says 'I'm not involved'. It says it with a pattern of lemons.",
            "difficulty": "easy",
            "critical_success": "Both sides see the tea towel and stop. A gnome lowers its arm. A beam turns off. For a full minute, there is a deep, wonderful silence.",
            "success": "The tea towel works. The shooting slows. Both sides tip their hats, then go back to it elsewhere.",
            "mild_success": "The tea towel gets you a pause. Both sides nod, then resume, aiming slightly left.",
            "mild_failure": "The tea towel is mistaken for a flag of surrender. Both sides accept it, and you are somehow both defeated and victorious.",
            "failure": "Neither side recognises a tea towel as a flag. It's burnt, and the lemon pattern is lost.",
            "critical_failure": "Someone says the lemons are a secret signal. Now both sides think you're a spy for the other.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "followup": {"event": "war_leak", "in_days": 1},
            "failure_followup": {"event": "war_leak", "in_days": 1},
        },
    ],
}
