# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_night_watch [museum/night_watch.py]: set_a_trap on high success (in 4 to 10 days)
# --- End of story links ---

# The Season Ticket

EVENT = {
    "id": "mus_season_ticket",
    "title": "The Season Ticket",
    "description": "The very old pigeon you caught at the museum is on your windowsill. It holds its season ticket, the card that lets it into the museum all year, in its beak. The ticket has run out, and it seems to think that is your fault.",
    "after": {
        "event": "mus_night_watch",
        "option": "set_a_trap",
        "outcome": "success",
        "in_days": [4, 10],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Renew it for the pigeon",
            "description": "It's only fair.",
            "critical_success": "The museum manager is so touched that she renews it for free and gives you one to match.",
            "success": "A new ticket. The pigeon bows, very stiffly.",
            "mild_success": "The pigeon accepts it, but complains about the photo.",
            "mild_failure": "The form wants the pigeon's postcode.",
            "failure": "You pay for the wrong year.",
            "critical_failure": "You buy a family ticket by mistake. The family arrives.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Smuggle it in under your coat",
            "description": "Who's to know?",
            "critical_success": "It sits perfectly still all afternoon and is mistaken for a new exhibit, with applause.",
            "success": "In and out, one very happy pigeon.",
            "mild_success": "It coos at the desk, but the woman there pretends not to hear.",
            "mild_failure": "It gets out in the thimble room.",
            "failure": "It gets out in the Bronze Age room and you're asked to leave with it.",
            "critical_failure": "It gets out, fetches its friends and they all want in. There's a bill for the cleaning.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S", "social": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Say the museum is shut",
            "conduct": "shifty",
            "description": "A small untruth.",
            "critical_success": "The pigeon believes you and takes up gardening. Your window boxes have never looked better.",
            "success": "It thinks it over and leaves.",
            "mild_success": "It leaves, looking back twice.",
            "mild_failure": "It waits, to see whether the museum opens.",
            "failure": "It walks to the museum, finds it open and walks back to tell you.",
            "critical_failure": "It moves onto your windowsill for good, facing in.",
            "effects": {"stress": "-S"},
            "difficulty": "easy",
        },
    ],
}
