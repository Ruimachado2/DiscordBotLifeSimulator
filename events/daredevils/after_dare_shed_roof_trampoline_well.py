# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_shed_roof_trampoline [daredevils/shed_roof_trampoline.py]: tell_next_door on a win (in 2 to 8 days)
# --- End of story links ---

# Follows dare_shed_roof_trampoline, when "tell_next_door" went well.

EVENT = {
    "id": "after_dare_shed_roof_trampoline_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_shed_roof_trampoline",
        "option": "tell_next_door",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Trampoline Is Yours",
    "description": "You told next door and everyone got down off the shed in one piece. Now next door is having a clear-out, and offers the trampoline to **the only one they trust**.",
    "options": [
        {
            "label": "Set it up safely",
            "description": "Flat ground, no sheds",
            "critical_success": "With a new cover and net it's the pride of the road, and friends bring snacks all summer.",
            "success": "Bouncing, safely, forever.",
            "mild_success": "It's on a slight slope. You bounce sideways.",
            "mild_failure": "The hole has grown.",
            "failure": "A spring pings off and finds your shin.",
            "critical_failure": "It takes off in a gust and flattens the fence.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sell it",
            "description": "Someone will want it",
            "critical_success": "A buyer who loves circuses pays a lot of money, hole and all, and says the hole is the best part.",
            "success": "Gone by teatime, with cash in hand.",
            "mild_success": "You get a small amount and keep a spring.",
            "mild_failure": "Nobody will take the hole.",
            "failure": "The buyer wants money back.",
            "critical_failure": "It falls off the trailer and lands on a parked bicycle.",
            "critical_success_effects": {"money": 250},
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Turn it into a bed",
            "description": "Stargazing",
            "critical_success": "You and your mates lie on it naming stars. It's the best night you can remember.",
            "success": "A lovely, gently sagging evening.",
            "mild_success": "Nice until the dew comes.",
            "mild_failure": "Everyone rolls into the hole.",
            "failure": "A fox joins you and won't leave.",
            "critical_failure": "You fall asleep and wake in a downpour, stuck fast in the middle.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-XS", "stress": "+S"},
            "checks": {"social": 1},
        },
    ],
}
