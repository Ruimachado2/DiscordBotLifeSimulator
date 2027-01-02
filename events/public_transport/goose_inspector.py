# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   bus_goose_memory [public_transport/goose_memory.py]: hide_in_the_toilet on a loss (in 4 to 10 days)
# --- End of story links ---

# Tickets, Said the Goose

EVENT = {
    "id": "bus_goose_inspector",
    "faction": "geese",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Tickets, Said the Goose",
    "description": "The ticket inspector on the 5:40 is a goose in a peaked cap. It works down the carriage without hurry, and it has reached you.\n\nYou have a ticket. It is for yesterday.",
    "options": [
        {
            "label": "Offer yesterday's ticket boldly",
            "description": "Act very sure of yourself.",
            "critical_success": "The goose salutes you for your nerve, stamps it and lets you ride free for the rest of the week.",
            "success": "It peers at the date, then at you, and moves on.",
            "mild_success": "It clips a large hole in your ticket, and a small one in your sleeve.",
            "mild_failure": "It hisses until you buy another at the full fare.",
            "failure": "It issues a penalty and reads the amount out in honks.",
            "critical_failure": "It confiscates your shoes as security. The penalty letter arrives before you get home in your socks.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_lost": {
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "bus_goose_memory",
                                "option": "claim_to_be_your_own_cousin",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "It checks its notebook, finds you are the harmless cousin, and moves on.",
                    "failure": "It checks its notebook and asks which cousin you are. You hesitate. It "
                    "reads the penalty out in honks.",
                }
            ],
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Admit it and apologise",
            "conduct": "honest",
            "description": "Geese respect paperwork.",
            "critical_success": "The goose is so touched by your honesty that it shares its flask and marks you down as a friend of the railway.",
            "success": "It accepts the apology with a single, dignified nod.",
            "mild_success": "It accepts the apology, but makes you move to the seat by the toilet.",
            "mild_failure": "It makes you write the apology out properly. Twice.",
            "failure": "Apology noted. Penalty also noted, and collected.",
            "critical_failure": "It files your apology as a confession and reads it to the whole carriage.",
            "difficulty": "easy",
            "checks": {
                "happiness": -1,
            },
            "effects": {
                "stress": "-S",
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_lost": {
                "failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "bus_goose_inspector", "option": "admit_it_and_apologise"}
                        ]
                    },
                    "success": "It remembers that you owned up last time, and accepts with a single, dignified nod.",
                    "failure": "'Again,' it honks, more or less. Penalty noted, and collected.",
                },
            ],
        },
        {
            "label": "Hide in the toilet",
            "description": "It can't stay there for ever.",
            "critical_success": "The goose never finds you, and you come out to discover it has left you a complimentary biscuit by mistake.",
            "success": "You wait it out and emerge a free person.",
            "mild_success": "You escape the fine but miss your stop.",
            "mild_failure": "It waits outside, tapping. You are there a very long time.",
            "failure": "It has the key. Of course it has the key.",
            "critical_failure": "It locks you in and you go to the depot and back three times. Geese remember faces.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "happiness": "-S",
            },
            "critical_failure_sets": {
                "flags": ["mood_paranoid"],
            },
        },
    ],
}
