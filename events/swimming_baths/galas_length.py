# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   swim_chlorine_hair [swimming_baths/chlorine_hair.py]: swim_all_forty on a win (next day)
# --- End of story links ---

# The Sponsored Length

EVENT = {
    "id": "swim_galas_length",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Sponsored Length",
    "description": "The pool is doing a sponsored swim to mend its own roof. A woman with a clipboard has already written your name down for forty lengths.",
    "options": [
        {
            "label": "Swim all forty",
            "description": "You've been volunteered. Commit.",
            "critical_success": "You do sixty without noticing. The crowd chants and the roof fund overflows.",
            "success": "Forty lengths, job done, and you feel like a dolphin with a certificate.",
            "mild_success": "You manage twenty-six and count the rest generously.",
            "mild_failure": "Cramp at length twelve. You're towed in with a long pole.",
            "failure": "You do four, very slowly, and the clipboard woman writes something sharp.",
            "critical_failure": "You swim the whole thing in the wrong lane and none of it counts.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "hard",
            "effects": {
                "fitness": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "critical_success_sets": {
                "flags": ["mood_pumped"],
            },
        },
        {
            "label": "Count everyone else's lengths",
            "description": "A vital role.",
            "critical_success": "Your counting is so precise that you're made Official Counter for life and given a lanyard.",
            "success": "You count beautifully and the swimmers adore you.",
            "mild_success": "You count mostly right. One man insists he did two more.",
            "mild_failure": "You lose count and have to guess in front of the swimmers.",
            "failure": "You fall asleep on the bench and wake to angry wet people.",
            "critical_failure": "Your totals are read at the town hall and they're nonsense. The fund is in chaos.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+S",
            },
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {
                "rep": {
                    "council": "+1",
                },
            },
        },
        {
            "label": "Donate instead",
            "conduct": "kind",
            "description": "Buy your way out.",
            "critical_success": "Your coin turns out to be the one that reaches the target. They name a roof tile after you.",
            "success": "A generous gesture. The clipboard woman crosses you off, smiling.",
            "mild_success": "Accepted, with a small sigh about commitment.",
            "mild_failure": "She takes your money and your name stays on the list.",
            "failure": "You're charged per length for all forty.",
            "critical_failure": "Your money goes down the pool filter, and they ask for it again.",
            "effects": {
                "money": "-S",
                "happiness": "+S",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Send in Brenda's class as a relay",
            "description": "You taught them once. They remember.",
            "critical_success": "Twelve pensioners do a hundred lengths without getting their hair wet. The roof is mended twice over.",
            "success": "They share the forty out and finish singing.",
            "mild_success": "They manage it, with a long stop for a chat at twenty.",
            "mild_failure": "Half of them only do floating.",
            "failure": "They ask where Brenda is and get out.",
            "critical_failure": "They turn on you in the shallow end, with floats.",
            "conditions": {
                "happened": [
                    {
                        "event": "swim_brendas_noodle",
                        "option": "teach_it_exactly_her_way",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Enter the Pond as your relay team",
            "key": "member_frog_relay",
            "description": "They owe you a few lengths.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "Two hundred frogs do a length each. The roof fund can't count that high, and they name the shallow end after you.",
            "success": "The frogs do your forty between them without drawing breath.",
            "mild_success": "They manage thirty-odd, stopping to discuss each one.",
            "mild_failure": "The clipboard woman won't count anything under a foot long.",
            "failure": "The chlorine disagrees with them and you're left doing the apologising.",
            "critical_failure": "They get into the filter. The sponsored swim becomes a sponsored rescue.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
    ],
}
