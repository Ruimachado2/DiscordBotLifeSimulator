# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_council_fast_track [factions/after_faction_council_fast_track.py]: ask_about_that_old_fine on a win (in 2 to 8 days)
# --- End of story links ---

# Friendly visit: the council likes the character.

EVENT = {
    "id": "faction_council_fast_track",
    "title": "A Letter from the Council (A Nice One)",
    "description": "A brown envelope from the council. Your stomach drops. You open it. It says: 'Thank you for being an exemplary resident. Please find enclosed your Fast-Track Gold Card.'\n\nThe council has noticed you, and for once, that's a good thing.",
    "faction": "council",
    "conditions": {"rep": {"council": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Use the Gold Card for everything",
            "description": "Skip every queue in town.",
            "critical_success": "You skip the post office queue, the doctor's queue and a wedding queue. Your life is suddenly very efficient.",
            "success": "The Gold Card works like magic. Parking permit, bin collection, everything sorted in a day.",
            "mild_success": "The Gold Card works at the library and nowhere else. Still, the library is very quick now.",
            "mild_failure": "The Gold Card needs a form to activate it. The form needs a Gold Card.",
            "failure": "You flash the Gold Card at a bouncer. It's not that kind of card.",
            "critical_failure": "You use the Gold Card so much that the council suspends it for 'excessive civic enthusiasm'.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask about that old fine",
            "description": "Now's your chance.",
            "critical_success": "The council cancels every fine you've ever had and sends a refund with interest. You frame the letter.",
            "success": "Your old fine is quietly forgiven. A small refund arrives too.",
            "mild_success": "The fine is halved. You'll take it.",
            "mild_failure": "The fine is moved to a different department. It's still there.",
            "failure": "Asking about the fine reminds them about the fine. It doubles.",
            "critical_failure": "They find three more fines you didn't know about. One is for 1987.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "stress": "-S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_parking_fine_appeal",
                                "option": "appeal_it_in_writing",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "It's the parking fine you once fought. The Gold Card wipes it out and a small refund arrives too.",
                    "failure": "It's that parking fine again. Asking about it wakes it up, and it doubles.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "money_parking_fine_appeal",
                                "option": "go_to_the_council_in_person",
                                "outcome": "loss",
                            }
                        ]
                    },
                    "success": "It's the parking fine you once fought. The Gold Card wipes it out and a small refund arrives too.",
                    "failure": "It's that parking fine again. Asking about it wakes it up, and it doubles.",
                },
            ],
        },
        {
            "label": "Volunteer for a council committee",
            "description": "Give back. Be on a committee.",
            "critical_success": "You're made chair of the Committee for Committees. You're very good at it, and everyone respects you.",
            "success": "You join the parks committee and save a bench. People thank you in the street.",
            "mild_success": "The meetings are long, but the biscuits are good and you feel useful.",
            "mild_failure": "The committee meets at eight in the morning on Saturdays. Every Saturday.",
            "failure": "You accidentally vote to pave over the duck pond. The ducks find out.",
            "critical_failure": "You're blamed for the new parking scheme. Your wheelie bin gets a ticket from your own committee.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1"}},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_doorstep_dump",
                                "option": "ring_the_council",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "'You're the doorway with the canoe,' they say warmly. You join the parks committee and save a bench.",
                }
            ],
        },
    ],
}
