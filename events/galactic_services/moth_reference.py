# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   services_odd_job [galactic_services/night_shift.py]: any option except say_no_thanks_and_rest, offer_to_move_the_abandoned_saucer on a win (next day)
# --- End of story links ---

# Follows a good shift for the moth manager (services_odd_job): he wants you to stay on.

EVENT = {
    "id": "services_moth_promotion",
    "title": "The Moth Would Like to Promote You",
    "description": "The gentle moth with the lanyard is waiting by the till where you did your shift. He has made you a name badge. It says 'ASSISTANT (PERMANENT?)' and the question mark is very small and very hopeful.",
    "place": "galactic_services",
    "once": True,
    "after": [
        {"event": "services_odd_job", "outcome": "win", "in_days": 1, "option": "work_the_till"},
        {
            "event": "services_odd_job",
            "outcome": "win",
            "in_days": 1,
            "option": "mop_the_corridors",
        },
        {
            "event": "services_odd_job",
            "outcome": "win",
            "in_days": 1,
            "option": "dress_as_pump_pump_and_wave",
        },
    ],
    "options": [
        {
            "label": "Wear the badge for now",
            "description": "Just while you're here.",
            "critical_success": "You run pump nine like a dream. The moth pays in real money, a proper amount, and cries into his lanyard.",
            "success": "A good day's work and a fair envelope. The regulars are starting to know your face.",
            "mild_success": "You wear it. It sticks to your jumper and won't come off.",
            "mild_failure": "Your first task is the gents on a zero-gravity day.",
            "failure": "The badge is for someone called Pauline, and Pauline comes back.",
            "critical_failure": "You've accidentally signed up until the next ice age. The moth is so pleased.",
            "effects": {"money": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask him about the way out",
            "description": "He's been here longer than anyone.",
            "critical_success": "He tells you everything: the shuttle, the queue, the driver's favourite biscuit. You feel you could leave any day you like.",
            "success": "He draws the shuttle route on a napkin and wishes you well, softly.",
            "mild_success": "He knows, but it's nearly his break.",
            "mild_failure": "He looks so sad you end up promising to visit.",
            "failure": "He changes the subject to mops.",
            "critical_failure": "He thinks you hate it here and goes to sit in the freezer aisle.",
            "effects": {"intelligence": "+M", "stress": "-M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Gently say no",
            "description": "You've got a home to get to.",
            "critical_success": "He understands completely, writes you the finest reference in the galaxy and slips a voucher inside.",
            "success": "He nods, keeps the badge in a drawer 'just in case' and buys you a coffee.",
            "mild_success": "He says that's fine in a voice that is not fine.",
            "mild_failure": "He follows you round the food court, sighing.",
            "failure": "He takes back the vouchers from your shift.",
            "critical_failure": "His wings droop. The whole mall's lights droop with them.",
            "effects": {"stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS", "happiness": "-S"},
        },
    ],
}
