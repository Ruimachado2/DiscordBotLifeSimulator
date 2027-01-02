# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_junk_drawer_depths [home_life/junk_drawer_depths.py]: shut_it_firmly_and_walk_away on a loss (in 2 to 8 days)
# May book:
#   then_home_junk_drawer_depths [home_life/then_home_junk_drawer_depths.py]: manage_without_the_key on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows home_junk_drawer_depths, when "shut_it_firmly_and_walk_away" went badly.

EVENT = {
    "id": "after_home_junk_drawer_depths",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_junk_drawer_depths",
        "option": "shut_it_firmly_and_walk_away",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Drawer Strikes Again",
    "description": "Trying to shut the junk drawer and walk away did not go your way. Today you need the spare key, and **you know exactly which drawer it's in**.",
    "options": [
        {
            "label": "Go in with oven gloves",
            "description": "Protection first.",
            "critical_success": "You get the key and an envelope of forgotten money, and the drawer gives up for good.",
            "success": "You get the key and keep all your fingers.",
            "mild_success": "You get the key, along with a fistful of old batteries.",
            "mild_failure": "The gloves are too thick to pick anything up.",
            "failure": "The drawer takes a glove.",
            "critical_failure": "The drawer comes out entirely and lands on your foot.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Tidy it at last",
            "description": "Settle this.",
            "critical_success": "By evening it glides like silk and you feel you could achieve anything.",
            "success": "It's tidy, it shuts and there's the key.",
            "mild_success": "You tidy the top layer and find the key underneath.",
            "mild_failure": "You find forty keys and no idea which is which.",
            "failure": "You bin the key with the takeaway menus.",
            "critical_failure": "You pull too hard and the drawer's contents cover the whole kitchen.",
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"fitness": 1},
        },
        {
            "label": "Manage without the key",
            "description": "Some doors stay shut.",
            "critical_success": "The key turns out to have been in your coat all along.",
            "success": "You find another way round and feel clever.",
            "mild_success": "You manage, with a slight bit of clambering.",
            "mild_failure": "You wait on the step for a long while.",
            "failure": "You pay a locksmith.",
            "critical_failure": "You break a window to get at something that wasn't locked.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-M", "critical_failure": -150},
        },
    ],
}
