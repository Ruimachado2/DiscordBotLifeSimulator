# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_arrival [street_war/war_arrival.py]: any option (next day)
# May book:
#   war_crossfire [street_war/war_crossfire.py]: stay_out_of_it (next day)
#   war_liaison [street_war/war_liaison.py]: stand_with_the_aliens (next day), if its conditions hold
#   war_muster [street_war/war_muster.py]: stand_with_the_street (next day), if its conditions hold
#   war_summit [street_war/war_summit.py]: call_a_peace_summit (next day), if its conditions hold
# --- End of story links ---

# The Street War, part two (after war_arrival): the Hedge Incident. The
# community picks a side (or a summit, or neither), and the flag chosen
# decides which of the four middle cards comes next: war_muster (street),
# war_liaison (aliens), war_summit (diplomat), war_crossfire (neither).

EVENT = {
    "id": "war_first_strike",
    "title": "The Hedge Incident",
    "description": (
        "At six o'clock this morning a tractor beam lifted Mr Pemberton's prize topiary "
        "swan off the front of number 8 and set it, very gently, on the saucer's roof.\n\n"
        "By five past, Mr Pemberton, in a dressing gown and his ceremonial hat, had put a "
        "wheel clamp on the saucer's landing leg and pinned up a Notice. The Notice has "
        "bullet points.\n\n"
        "Znarf has beamed a Notice back. The two Notices crossed in mid-air. Now both "
        "sides are looking at you. 'You,' says Mr Pemberton, 'know them.'"
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Stand with the street",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "min": 3,
                            },
                        },
                    },
                    "success": "{neighbour} vouches for you before you've opened your mouth, then lends you the good hat.",
                },
                {
                    "conditions": {
                        "cast": {
                            "neighbour": {
                                "max": -3,
                            },
                        },
                    },
                    "failure": "{neighbour} says you can't be trusted. The street puts you on 'tea duty' and watches you.",
                },
            ],
            "description": "They're your neighbours. You've known them for years, and they know where you live.",
            "critical_success": "Mr Pemberton salutes you. Then the street salutes you. You're the Chief Marshal of the Neighbourhood Defence before you've finished your tea.",
            "success": "The street is delighted to have you. Mr Pemberton lends you the good hat.",
            "mild_success": "The street gives you a high-vis jacket. It's a bit small, but it's a start.",
            "mild_failure": "The street takes you on, but only because you've got a ladder.",
            "failure": "The street puts you on 'tea duty' and watches you, in case you're a spy.",
            "critical_failure": "You say 'for the street!' with such force that you fall off a wall. You're on the side of the street, though, and so is the wall.",
            "checks": {"social": 1},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_side_street"], "rep": {"neighbours": "+2"}},
            "failure_sets": {"flags": ["war_side_street"], "rep": {"neighbours": "+1"}},
            "followup": {"event": "war_muster", "in_days": 1},
            "failure_followup": {"event": "war_muster", "in_days": 1},
        },
        {
            "label": "Stand with the aliens",
            "description": "Somebody has to. They did bring a casserole.",
            "critical_success": "Znarf is overcome and declares you 'Honorary Earthling-in-Chief'. You get a badge that glows. The street goes quiet.",
            "success": "The aliens are delighted. You're given a lanyard that says 'LIAISON'. The street is not.",
            "mild_success": "The aliens give you a visitor's badge and a bag of sweets. The street writes your name in the little book again.",
            "mild_failure": "The aliens are happy to have you, but they spell your name wrong on the badge for days.",
            "failure": "The aliens put you on 'translation duty'. You don't speak their language and they don't speak yours. Mr Pemberton takes note.",
            "critical_failure": "You declare the street 'fine with it', through an alien megaphone, in front of the whole street. You're their side now, publicly.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["war_side_aliens"], "rep": {"neighbours": "-2"}},
            "failure_sets": {"flags": ["war_side_aliens"], "rep": {"neighbours": "-3"}},
            "followup": {"event": "war_liaison", "in_days": 1},
            "failure_followup": {"event": "war_liaison", "in_days": 1},
        },
        {
            "label": "Call a peace summit",
            "description": "Sit them down, bring out the good biscuits and talk like adults.",
            "critical_success": "Both sides agree to talks. Mr Pemberton and Znarf shake hands, awkwardly, over the swan. It's a start, and a miracle.",
            "success": "Both sides agree to talks, though they'd both rather not. You're put in charge of the biscuits.",
            "mild_success": "One side agrees to talks, and the other agrees to 'think about it'. It's close enough.",
            "mild_failure": "Both sides agree to talks, then argue about who should speak first. The summit is booked, though.",
            "failure": "Both sides agree to talks, mainly to tell you how wrong you are. You'll host it, in your lounge.",
            "critical_failure": "Both sides agree that you are the problem and that you should host. The summit is in your front room, in two days, with no biscuits.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20},
            "sets": {"flags": ["war_diplomat"]},
            "failure_sets": {"flags": ["war_diplomat"]},
            "followup": {"event": "war_summit", "in_days": 1},
            "failure_followup": {"event": "war_summit", "in_days": 1},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Stay out of it",
            "description": "It's a hedge. It's a swan. It's none of your business.",
            "critical_success": "You go to work, return, eat toast and watch telly, and when you look up the whole thing has been forgotten. For one evening, you win.",
            "success": "You stay out of it. You have a quiet day. It almost feels like peace.",
            "mild_success": "You stay out of it, mostly. The noise is only just audible over the telly.",
            "mild_failure": "You stay out of it, but someone lobs a gnome through your window as a 'warning'.",
            "failure": "Both sides call you a coward, one after the other, at the front door, in different voices.",
            "critical_failure": "Both sides call you a coward, then agree on it. It's their first deal, and it's about you.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_success": "You pop to the shops, come home, eat toast and watch telly, and when you look up the whole thing has been forgotten. For one evening, you win.",
                }
            ],
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "followup": {"event": "war_crossfire", "in_days": 1},
            "failure_followup": {"event": "war_crossfire", "in_days": 1},
            "money_lost": {"mild_failure": "-S"},
        },
    ],
}
