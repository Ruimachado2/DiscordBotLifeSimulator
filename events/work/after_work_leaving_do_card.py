# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_leaving_do_card [work/leaving_do_card.py]: write_something_heartfelt on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_leaving_do_card, when "write_something_heartfelt" went well.

EVENT = {
    "id": "after_work_leaving_do_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_leaving_do_card",
        "option": "write_something_heartfelt",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Maureen Has Retired",
    "description": "Maureen kept **the message you wrote on her leaving card**. Now she has time on her hands, a narrowboat and a list of the people who were nice to her. You're on it.",
    "options": [
        {
            "label": "Go for a trip on the boat",
            "description": "Thirty-one years of stories.",
            "critical_success": "A golden day, and she insists you take the savings bonds she has forgotten about twice.",
            "success": "Ducks, tea and very good gossip.",
            "mild_success": "A slow, pleasant trip, with one long story about account books.",
            "mild_failure": "She audits your lunch.",
            "failure": "You're put in charge of the lock.",
            "critical_failure": "You open the wrong gate and drain the canal. Maureen is thrilled, but the bill is yours.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15, "health": "-XS"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": -180},
        },
        {
            "label": "Ask her for money advice",
            "description": "She knows where every penny goes.",
            "critical_success": "She finds a small fortune you're owed and tears up with pride.",
            "success": "She sorts your bills and saves you a tidy sum.",
            "mild_success": "She gives you one good tip about jars.",
            "mild_failure": "She looks at your figures and sighs for some time.",
            "failure": "Her advice is from 1993.",
            "critical_failure": "She finds something you owe, and she's too honest not to report it.",
            "effects": {"intelligence": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Send her a plant instead",
            "description": "Keep it warm but brief.",
            "critical_success": "She sends back a cake, a cheque for the pot and a photo of the plant steering.",
            "success": "She names it after you. It's thriving.",
            "mild_success": "It lives on the roof of the boat.",
            "mild_failure": "It falls in at the first bridge.",
            "failure": "It's the sort that makes her sneeze.",
            "critical_failure": "It's poisonous to ducks, and the ducks have contacted her.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
    ],
}
