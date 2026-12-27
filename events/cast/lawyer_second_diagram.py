# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_lawyer_retainer [cast/lawyer_retainer.py]: shut_the_door_on_the_lot_of_them on a big loss (in 3 to 8 days)
# May book:
#   net_diagram_gallery [internet_fame/diagram_gallery.py]: draw_three_diagrams_back on extreme success (in 2 to 8 days)
# --- End of story links ---

# The gnome man, ignored once, is back with more paperwork.

EVENT = {
    "id": "cast_lawyer_second_diagram",
    "title": "Now With Two Diagrams",
    "stages": [
        "adult",
        "senior",
    ],
    "conditions": {
        "cast": {
            "lawyer": "met",
        },
    },
    "after": {
        "event": "cast_lawyer_retainer",
        "option": "shut_the_door_on_the_lot_of_them",
        "outcome": "big_loss",
        "in_days": [
            3,
            8,
        ],
    },
    "once": True,
    "description": "The man two doors down has not let the gnome go. His new letter has two diagrams, a timeline and a photograph of the gnome looking sad.\n\n{lawyer} is on the step again. He has brought the same tie and a slightly hurt expression.",
    "options": [
        {
            "label": "Let {lawyer} in this time",
            "description": "Grovel a little. There may be biscuits.",
            "critical_success": "{lawyer} forgives you at once, reads both diagrams upside down and wins so thoroughly that the man pays you for the bother.",
            "success": "{lawyer} sorts it in one long, meaningful stare. The gnome affair is over.",
            "mild_success": "{lawyer} gets it settled for a tube of glue and an apology.",
            "mild_failure": "{lawyer} is still a bit cross and naps through the first half.",
            "failure": "{lawyer} makes you pay for last time before he'll start on this time.",
            "critical_failure": "{lawyer} eats the second diagram, which was evidence in your favour.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
            "sets": {
                "cast": {
                    "lawyer": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "lawyer": "+1",
                },
            },
        },
        {
            "label": "Draw three diagrams back",
            "description": "Escalate. In crayon if you must.",
            "critical_success": "Your third diagram is a masterpiece. The man withdraws the claim and asks if he can frame it.",
            "success": "Outgunned, the man gives up. {lawyer} wags despite himself.",
            "mild_success": "You reach a draw, diagram for diagram.",
            "mild_failure": "He sends four.",
            "failure": "Your diagram accidentally proves his point.",
            "critical_failure": "It goes to eleven diagrams each and then you lose, and pay for the gnome and the paper.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "lawyer": "+1",
                },
            },
        },
        {
            "label": "Buy the man a new gnome",
            "description": "It's cheaper than feelings.",
            "critical_success": "The new gnome is so fine that the man gives you the old one, which turns out to be worth something.",
            "success": "The man is delighted. {lawyer} looks faintly disappointed at the lack of a fight.",
            "mild_success": "He accepts it, though it isn't the same gnome.",
            "mild_failure": "You buy the wrong size.",
            "failure": "He now says you owe him for two gnomes' distress.",
            "critical_failure": "He draws a diagram of everything wrong with the new gnome, and you pay for that one too.",
            "effects": {
                "money": "-S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_sets": {
                "cast": {
                    "lawyer": "-1",
                },
            },
        },
    ],
}
