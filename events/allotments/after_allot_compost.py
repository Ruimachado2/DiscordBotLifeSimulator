# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_compost [allotments/compost.py]: write_it_a_strong_letter on a win (in 2 to 8 days)
# May book:
#   then_allot_compost [allotments/then_allot_compost.py]: write_to_the_marrow on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows allot_compost, when "write_it_a_strong_letter" went well.

EVENT = {
    "id": "after_allot_compost",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "allot_compost",
        "option": "write_it_a_strong_letter",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "adult",
        "senior",
    ],
    "title": "The Pen is Mightier",
    "description": "Ever since your **strong letter calmed down the compost heap**, people have been bringing you their difficult things. A man from the allotments wants you to write one to a giant vegetable, a marrow, that will not stop growing.",
    "options": [
        {
            "label": "Write to the marrow",
            "description": "Firm but fair",
            "critical_success": "The marrow stops at once, at exactly show size. It wins first prize and you're given half the glory.",
            "success": "The marrow takes the hint and stops growing.",
            "mild_success": "It slows to a respectable rate.",
            "mild_failure": "The marrow grows over your second paragraph.",
            "failure": "It doubles overnight, apparently out of spite.",
            "critical_failure": "The marrow bursts the greenhouse and the letter is blamed.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Set up as a letter writer",
            "description": "A box to sit on, a sign and a pen",
            "critical_success": "The queue goes on and on. You leave with full pockets and a sack of onions.",
            "success": "Three clients, three results and a few coins.",
            "mild_success": "One client, who pays in radishes and a little change.",
            "mild_failure": "Your only client wants to write to the rain.",
            "failure": "A hedge takes offence at your tone.",
            "critical_failure": "You write to the wrong slug and have to make good on a trampled frame.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell them to talk to it",
            "description": "You only write to compost",
            "critical_success": "They have a heart to heart with the marrow. Both cry. It stops growing and they bring you a pie.",
            "success": "They try a quiet word, and it seems to listen.",
            "mild_success": "The marrow hears them out and carries on a bit.",
            "mild_failure": "They say the wrong thing and it swells.",
            "failure": "They blame your refusal at great length over the fence.",
            "critical_failure": "The marrow rolls off its bed and across your foot.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15, "health": "-S"},
        },
    ],
}
