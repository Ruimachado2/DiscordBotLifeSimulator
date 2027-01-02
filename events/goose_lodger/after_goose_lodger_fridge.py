# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   goose_lodger_fridge [goose_lodger/fridge.py]: fit_a_lock_to_the_fridge on a win (in 2 to 8 days)
# --- End of story links ---

# Follows goose_lodger_fridge, when "fit_a_lock_to_the_fridge" went well.

EVENT = {
    "id": "after_goose_lodger_fridge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["goose_lodger"],
    },
    "after": {
        "event": "goose_lodger_fridge",
        "option": "fit_a_lock_to_the_fridge",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Goose-Proof Lock",
    "description": "Your fridge lock actually held against a goose, and word has got out. There's a **queue on your path**: neighbours with biscuit tins, bread bins and one cool box, all wanting one fitted.",
    "options": [
        {
            "label": "Go into business",
            "description": "Locks fitted while you wait",
            "critical_success": "You fit locks all afternoon and go home with a heavy pocket and a waiting list.",
            "success": "Happy customers, safe sandwiches, a tidy sum.",
            "mild_success": "You manage two locks. They pay in cash and leftover quiche.",
            "mild_failure": "You lock a man's glasses in his own bread bin.",
            "failure": "Your second lock comes off in someone's hand. You give refunds.",
            "critical_failure": "A goose watches your demonstration, learns it and teaches the others.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Show them for free",
            "description": "A street-wide pantry defence",
            "critical_success": "The whole street is secured by teatime and someone names a biscuit tin after you.",
            "success": "Everyone learns how to do it. You're very popular.",
            "mild_success": "Most of them get it. One needs you again tomorrow.",
            "mild_failure": "They watch politely and ask you to just do it for them.",
            "failure": "Mr Pemberton insists on measuring the lock for an hour.",
            "critical_failure": "Someone's lock jams with the birthday cake inside, five minutes before the party.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Say it's a family secret",
            "description": "Stay the only one who can",
            "critical_success": "The mystery makes you a local legend. Someone leaves a pie on your step as a bribe.",
            "success": "They go away impressed.",
            "mild_success": "Most leave. One lurks behind the hedge.",
            "mild_failure": "They think you're being odd.",
            "failure": "They say you've been acting strange since that goose moved in.",
            "critical_failure": "Somebody breaks your lock trying to see how it works.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-XS"},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
