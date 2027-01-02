# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_job_soup_taster [weird_jobs/after_job_soup_taster.py]: invent_your_own_recipe on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_job_soup_taster, when "invent_your_own_recipe" went well.

EVENT = {
    "id": "then_job_soup_taster",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_job_soup_taster",
        "option": "invent_your_own_recipe",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Great Soup Cook-off",
    "description": "**The soup you invented was a success.** Somebody has talked about it, and now there's an entry form for the town soup cook-off on your mat with your name already filled in.",
    "options": [
        {
            "label": "Enter the same soup",
            "description": "Don't change a thing",
            "critical_success": "You easily win first place. There's a cash prize and a very small golden spoon.",
            "success": "A prize ribbon, and lots of people ask for more.",
            "mild_success": "A special mention, mostly for effort.",
            "mild_failure": "It doesn't reheat as well.",
            "failure": "The judge asks what colour that is meant to be.",
            "critical_failure": "You trip at the judging table and the head judge wears your soup.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"money": "-XS", "stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Go wildly ambitious",
            "description": "Three soups in one",
            "critical_success": "It's a sensation, and a stall owner pays you there and then for the recipe.",
            "success": "Bold, odd and much admired.",
            "mild_success": "Two of the three soups are good.",
            "mild_failure": "They've mixed into one brown mush.",
            "failure": "The pumpkin explodes.",
            "critical_failure": "Your pan sets the bunting alight, and the organisers send the bill.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer to judge instead",
            "description": "All soup, no washing up",
            "critical_success": "You judge so fairly that everyone's happy, and you go home fed for a week.",
            "success": "Twelve soups, one happy tummy.",
            "mild_success": "You manage nine and need a lie down.",
            "mild_failure": "You burn your tongue on the first and guess the rest.",
            "failure": "The runner-up wants to complain to you.",
            "critical_failure": "You pick the tinned one, and the whole town knows it.",
            "effects": {"social": "+M"},
            "failure_effects": {"health": "-XS", "stress": 15},
            "conduct": "honest",
        },
    ],
}
