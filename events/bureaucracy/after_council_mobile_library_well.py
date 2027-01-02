# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_mobile_library [bureaucracy/council_mobile_library.py]: borrow_as_much_as_you_can on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_mobile_library, when "borrow_as_much_as_you_can" went well.

EVENT = {
    "id": "after_council_mobile_library_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_mobile_library",
        "option": "borrow_as_much_as_you_can",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Something in the Margins",
    "description": "Among the armful you borrowed from the mobile library is an old recipe book. Pencilled in the margin of page 40 is: **'Whatever you do, make this.'**",
    "options": [
        {
            "label": "Make it",
            "description": "Turnip, ginger, mystery",
            "critical_success": "It's the best thing you've ever eaten. A café asks to buy the recipe off you.",
            "success": "Delicious. The whole house smells of holidays.",
            "mild_success": "It's strange, but you want more.",
            "mild_failure": "It tastes of hot pencil.",
            "failure": "It sets like concrete in the pan.",
            "critical_failure": "The pan boils over and takes the hob, the tea towels and your dignity.",
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Find who wrote it",
            "description": "Ask around",
            "critical_success": "It was a sweet old cook who's waited thirty years for someone to notice. You're fed for a week.",
            "success": "You trace the writer's friend and hear a lovely story over tea.",
            "mild_success": "Someone thinks they know, but can't remember.",
            "mild_failure": "Seven people claim it and argue.",
            "failure": "You knock on the wrong door and are sold double glazing.",
            "critical_failure": "Everybody assumes you wrote in a library book and you pay for it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Add your own note",
            "description": "Pass it on",
            "critical_success": "Your note starts a trail. Soon the whole town is borrowing the book to add theirs.",
            "success": "You write 'good luck' and feel part of something.",
            "mild_success": "You write it, then worry about the rules.",
            "mild_failure": "Your pencil goes through the page.",
            "failure": "You're caught writing in it and get a long stare.",
            "critical_failure": "You write in ink. There's a replacement charge and a leaflet.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
