# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_open_day [bureaucracy/council_open_day.py]: try_the_tombola on a win (in 2 to 8 days)
# May book:
#   then_council_open_day [bureaucracy/then_council_open_day.py]: draw_it_fair_and_square on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_open_day, when "try_the_tombola" went well.

EVENT = {
    "id": "after_council_open_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_open_day",
        "option": "try_the_tombola",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Lucky Streak",
    "description": "Since you **won a prize on the town hall tombola**, people say you're lucky. You're invited to pick the tickets at the next raffle, where people are already arguing about the top prize.",
    "options": [
        {
            "label": "Draw it fair and square",
            "description": "Eyes shut, sleeve rolled",
            "critical_success": "The winner is the sweetest person in the room, who shares the hamper with you.",
            "success": "A clean draw and warm applause.",
            "mild_success": "Fair enough, though two people want to check the drum.",
            "mild_failure": "You draw your own ticket and have to put it back.",
            "failure": "The drum falls off its stand and tickets go everywhere.",
            "critical_failure": "You draw the organiser's cousin and the room turns on you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Buy a ticket yourself",
            "description": "You're on a lucky run.",
            "critical_success": "You win again, a fat envelope this time, and somehow everyone is thrilled for you.",
            "success": "You win a small voucher.",
            "mild_success": "You win a tin of peaches.",
            "mild_failure": "Not a thing.",
            "failure": "You buy a great many tickets and win none.",
            "critical_failure": "You win and are accused of rigging it, and give it all back with extra.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Slip it to someone who needs it",
            "description": "A little secret trick",
            "critical_success": "The hamper goes to the right person, nobody suspects and you glow for days.",
            "success": "A deserving winner and no fuss.",
            "mild_success": "It works, though someone looks at you a bit suspiciously.",
            "mild_failure": "Your fingers fumble and you get a stranger's ticket.",
            "failure": "The tickets fall out of your sleeve.",
            "critical_failure": "You're caught by a councillor and made to apologise to the whole hall.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "standing": {
                "failure": {"council": "-1"},
                "critical_failure": {"council": "-1", "neighbours": "-1"},
            },
        },
    ],
}
