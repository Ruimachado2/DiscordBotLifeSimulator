# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_parking_fine_2090 [time_travel/time_parking_fine_2090.py]: appeal_it on a loss (in 2 to 8 days)
# May book:
#   then_time_parking_fine_2090 [time_travel/then_time_parking_fine_2090.py]: make_friends_with_trevor_9 on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_parking_fine_2090, when "appeal_it" went badly.

EVENT = {
    "id": "after_time_parking_fine_2090",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_parking_fine_2090",
        "option": "appeal_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Hearing of 2090",
    "description": "**Your appeal against the fine from 2090 has not got you off.** A small speaker has appeared on your bus stop, and Trevor-9 would like to hear your side in person, or near enough.",
    "options": [
        {
            "label": "Plead your case",
            "description": "You have never parked there. Then.",
            "critical_success": "You're so persuasive that Trevor-9 weeps oil, tears up the fine and sends compensation.",
            "success": "The case is dropped. Trevor-9 wishes you a nice century.",
            "mild_success": "The fine is halved and you're warned about your tone.",
            "mild_failure": "You argue yourself into admitting a second offence.",
            "failure": "Trevor-9 plays your own words back to you, from next week.",
            "critical_failure": "You're found guilty in three centuries at once and fined in all of them.",
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_success": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Make friends with Trevor-9",
            "description": "A warden is a person too, more or less.",
            "critical_success": "It turns out Trevor-9 has never been asked how his day was. The paperwork gets lost on purpose.",
            "success": "A warm chat, and your file slips to the bottom of the pile.",
            "mild_success": "You're friends, but rules are rules, mostly.",
            "mild_failure": "Trevor-9 says attempted friendship is noted.",
            "failure": "You ask after his family and they have all been unplugged since 2088.",
            "critical_failure": "Your kindness is logged as bribery.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Unplug the speaker",
            "description": "It's your bus stop.",
            "critical_success": "The speaker goes quiet, the file corrupts and 2090 never hears of you again.",
            "success": "Silence. You catch your bus in peace.",
            "mild_success": "It stops, then beeps at you from your pocket.",
            "mild_failure": "The speaker runs on the future and has no plug.",
            "failure": "The bus driver thinks you're vandalising the stop.",
            "critical_failure": "A much bigger speaker arrives, with a light.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
    ],
}
