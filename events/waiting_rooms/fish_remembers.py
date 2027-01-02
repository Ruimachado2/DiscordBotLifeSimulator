# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_dentist_fish [waiting_rooms/dentist_fish.py]: confess_to_it on a win (in 6 to 16 days)
# --- End of story links ---

# The Fish Remembers

EVENT = {
    "id": "wait_fish_remembers",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "wait_dentist_fish",
        "option": "confess_to_it",
        "outcome": "win",
        "in_days": [6, 16],
    },
    "title": "The Fish Remembers",
    "description": "You're back for your check-up. The large fish sees you come in, swims to the front of the tank and looks hard at your pockets. It remembers everything you confessed.",
    "options": [
        {
            "label": "Bring it up to date",
            "description": "Own up to everything since.",
            "critical_success": "You list every biscuit. The fish bows, and you go in to hear that your teeth have no holes at all.",
            "success": "It hears you out and blows one forgiving bubble. The check-up is painless.",
            "mild_success": "It forgives the biscuits but isn't sure about the fudge.",
            "mild_failure": "The receptionist takes notes for the dentist.",
            "failure": "Halfway through, the fish loses interest and you're left talking to a plastic castle.",
            "critical_failure": "The dentist overhears the word 'toffee' and books a whole morning.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Slip it a crumb",
            "description": "The sign says don't.",
            "critical_success": "The fish is yours for life. It distracts the dentist at exactly the right moment.",
            "success": "A quick, secret crumb. Now you and the fish have a deal.",
            "mild_success": "The crumb floats. The fish pretends it isn't involved.",
            "mild_failure": "The dentist sees and gives you a leaflet about fish.",
            "failure": "The fish spits it back at the glass with real force.",
            "critical_failure": "The whole packet goes in.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Claim you've given up sugar",
            "description": "Look it in the eye.",
            "critical_success": "It believes you, and by the end of the visit so do you.",
            "success": "It thinks about it and lets it go.",
            "mild_success": "It is not convinced, but it is polite.",
            "mild_failure": "A wrapper falls out of your sleeve.",
            "failure": "It turns its back and stays turned.",
            "critical_failure": "It taps the glass until the dentist comes to check your coat.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
