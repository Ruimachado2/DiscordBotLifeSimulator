# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_soup_taster [weird_jobs/soup_taster.py]: sneak_a_flask_in on a win (in 2 to 8 days)
# May book:
#   then_job_soup_taster [weird_jobs/then_job_soup_taster.py]: invent_your_own_recipe on a win (in 2 to 8 days)
# --- End of story links ---

# Follows job_soup_taster, when "sneak_a_flask_in" went well.

EVENT = {
    "id": "after_job_soup_taster",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "job_soup_taster",
        "option": "sneak_a_flask_in",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Soup to Spare",
    "description": "**You brought soup home from the soup factory, and it was noticed.** Someone nearby can smell as well as a dog, and is on your step holding an empty bowl.",
    "options": [
        {
            "label": "Share it round",
            "description": "There's enough for a few.",
            "critical_success": "Your soup supper brings the whole street, and they insist on collecting money for you.",
            "success": "Warm bowls and good company.",
            "mild_success": "It goes round, but you only get the bottom bit.",
            "mild_failure": "You add so much water that it's hardly soup any more.",
            "failure": "It spills on the best cushion.",
            "critical_failure": "Word gets out, and there's a queue with saucepans by dawn.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Keep it all",
            "description": "You did the carrying.",
            "critical_success": "You have the finest quiet supper of your life and feel enormously restored.",
            "success": "A full tummy and a locked door.",
            "mild_success": "Lovely soup, eaten slightly guiltily with the light off.",
            "mild_failure": "You burn your tongue rushing.",
            "failure": "The neighbour with the nose stays at the letterbox, sighing.",
            "critical_failure": "People hear you slurping and say you're mean with your soup.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "conduct": "selfish",
        },
        {
            "label": "Invent your own recipe",
            "description": "You're good at tasting.",
            "critical_success": "Your copy is better than the original, and a café buys the recipe.",
            "success": "A very decent pot, all your own work.",
            "mild_success": "Edible, if you don't ask about the colour.",
            "mild_failure": "It needs salt. Then it needs less salt.",
            "failure": "The pan is never the same again.",
            "critical_failure": "It sets solid and you give the bowl away with the soup still in.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
