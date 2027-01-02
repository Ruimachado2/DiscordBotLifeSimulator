# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_bucket_list [twilight/bucket_list.py]: put_the_list_back_in_the_drawer on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows twilight_bucket_list, when "put_the_list_back_in_the_drawer" went badly.

EVENT = {
    "id": "after_twilight_bucket_list",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "twilight_bucket_list",
        "option": "put_the_list_back_in_the_drawer",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "senior",
    ],
    "title": "Item One",
    "description": "**The list you pushed back in the drawer** will not leave you alone. You wake at five with item one in your head. It says, underlined three times: 'DO SOMETHING THAT WOULD SHOCK ME.'",
    "options": [
        {
            "label": "Have something pierced",
            "description": "One ear. Maybe two.",
            "critical_success": "You look magnificent. The sixteen-year-old in you faints with joy.",
            "success": "A tiny gold stud and a great big grin.",
            "mild_success": "You have one done and say it looks artistic.",
            "mild_failure": "It goes a bit red and you go a bit quiet.",
            "failure": "You faint in the shop and come round with a leaflet.",
            "critical_failure": "It swells to the size of a plum, and you have to explain it to everybody.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Go down the big slide",
            "description": "The one at the park, with the queue.",
            "critical_success": "You go so fast the children cheer and name it after you.",
            "success": "Wheee. Item one is well and truly crossed out.",
            "mild_success": "You go down slowly, squeaking.",
            "mild_failure": "You stick halfway and need a push.",
            "failure": "You shoot off the end into the puddle.",
            "critical_failure": "You're wedged at the top until the council arrives with margarine.",
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "checks": {"health": 1},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Argue with your younger self",
            "description": "Write a reply underneath.",
            "critical_success": "Your reply is so wise and funny that you read it at the library and get a standing ovation.",
            "success": "You explain what really mattered, and feel at peace.",
            "mild_success": "You get a page down before your tea goes cold.",
            "mild_failure": "Your younger self had some good points.",
            "failure": "You can't think of one shocking thing you've done, and sulk.",
            "critical_failure": "You talk yourself into every item on the list, and it's still only five in the morning.",
            "effects": {"intelligence": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"intelligence": 1},
        },
    ],
}
