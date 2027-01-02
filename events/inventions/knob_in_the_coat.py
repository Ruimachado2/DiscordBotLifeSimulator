# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_polite_doorknob [inventions/invent_polite_doorknob.py]: switch_it_off_and_use_a_normal_one on high failure (in 1 to 4 days)
# --- End of story links ---

# After You, Pocket

EVENT = {
    "id": "invent_knob_in_the_coat",
    "title": "After You, Pocket",
    "description": "The old polite doorknob is still in your coat pocket. It has been saying 'after you' to your keys for days, and now the keys won't come out.",
    "after": {
        "event": "invent_polite_doorknob",
        "option": "switch_it_off_and_use_a_normal_one",
        "outcome": "failure",
        "in_days": [
            1,
            4,
        ],
    },
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "options": [
        {
            "label": "Put it back on the door",
            "description": "It was never happier.",
            "critical_success": "It's so grateful that it starts holding the door for your shopping. Nobody knows how.",
            "success": "Back where it belongs, it says 'after you' and means it.",
            "mild_success": "It works, though it sulks on Mondays.",
            "mild_failure": "It goes on back to front and lets people out before they've come in.",
            "failure": "It won't turn until you say 'no, after you', for ever.",
            "critical_failure": "The door comes off with it.",
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Negotiate for the keys",
            "description": "Be as polite as it is.",
            "critical_success": "After an exchange of great courtesy it returns your keys and a coin you lost years ago.",
            "success": "You say 'no, please, after you' and out they come.",
            "mild_success": "You get the house key back. The shed key stays.",
            "mild_failure": "You're both too polite and nobody gets anywhere.",
            "failure": "You lose your temper, and it's very hurt.",
            "critical_failure": "You tear the pocket off your coat.",
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Leave it in there",
            "description": "It's company.",
            "critical_success": "It becomes your lucky knob. Doors open for you all over town.",
            "success": "You get used to it. It's nice to be offered things.",
            "mild_success": "It's quiet except on buses.",
            "mild_failure": "It offers 'after you' during a silence at the chemist's.",
            "failure": "It makes a hole in your pocket and now rolls about inside your coat.",
            "critical_failure": "You wash the coat. The washing machine now won't go first.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
                "happiness": "+XS",
            },
        },
    ],
}
