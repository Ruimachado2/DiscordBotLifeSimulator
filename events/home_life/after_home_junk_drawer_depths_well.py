# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_junk_drawer_depths [home_life/junk_drawer_depths.py]: shut_it_firmly_and_walk_away on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_junk_drawer_depths, when "shut_it_firmly_and_walk_away" went well.

EVENT = {
    "id": "after_home_junk_drawer_depths_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_junk_drawer_depths",
        "option": "shut_it_firmly_and_walk_away",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "One Useful Thing",
    "description": "You **shut the junk drawer** and walked away undefeated. Now something in the house has broken, and you have a strong feeling the fix is in there.",
    "options": [
        {
            "label": "Open it with respect",
            "description": "Ask nicely, take one thing",
            "critical_success": "The drawer offers exactly the right part, on top, shining. You thank it and close it gently.",
            "success": "You find what you need in under a minute. The drawer closes without complaint.",
            "mild_success": "You find something that will do, held on with an elastic band.",
            "mild_failure": "You find nine things that would fit a different house.",
            "failure": "The drawer jams open and you spend the evening with your hip against it.",
            "critical_failure": "The whole drawer comes off its runners, and forty-one batteries roll under the furniture for ever.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Buy a new one",
            "description": "Leave the drawer in peace",
            "critical_success": "The shopkeeper has one spare in the back and lets you have it for nothing. He nods, as if he knows all about drawers.",
            "success": "You buy the part, fit it and never disturb the drawer's peace.",
            "mild_success": "You buy a near match. It works if you don't breathe on it.",
            "mild_failure": "You buy the wrong size. The receipt goes in the drawer, naturally.",
            "failure": "You pay twice for two wrong ones.",
            "critical_failure": "You get home to hear the drawer rattle, open it and find the exact part, three of them.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Improvise the repair",
            "description": "Who needs the drawer",
            "critical_success": "Your repair with a spoon and string is so elegant you feel you could run a shop.",
            "success": "It holds. You are a genius of the household arts.",
            "mild_success": "It holds as long as nobody sneezes.",
            "mild_failure": "It falls apart twice and you pretend that was a test.",
            "failure": "You glue the broken thing to the table.",
            "critical_failure": "Your fix breaks the other half as well, and now you need two new things.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
