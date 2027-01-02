# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_cold_spot_sofa [supernatural/after_super_cold_spot_sofa.py]: knit_it_a_blanket on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_cold_spot_sofa, when "knit_it_a_blanket" went well.

EVENT = {
    "id": "then_super_cold_spot_sofa",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_cold_spot_sofa",
        "option": "knit_it_a_blanket",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Snow Day",
    "description": "**The cold spot took to the blanket you knitted.** Now it has frosted a little picture on the window: a hill, a sledge and two shapes on it, one of them wrapped in wool.",
    "options": [
        {
            "label": "Take it sledging",
            "description": "On a tea tray if need be",
            "critical_success": "There's one patch of snow in the whole town and it leads you to it. Best afternoon in ages.",
            "success": "A crisp walk, a tea tray and a very happy draught.",
            "mild_success": "The snow is mostly slush, but it cheers without making a sound.",
            "mild_failure": "The blanket blows off and you chase an invisible friend round the park.",
            "failure": "You go down the hill on your own, backwards.",
            "critical_failure": "The tray hits a bench. You're bruised, and it wants another go.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Make snow indoors",
            "description": "The freezer and a grater",
            "critical_success": "Your kitchen blizzard is magical. It's so grateful that it keeps your milk fresh for a month.",
            "success": "A gentle flurry over the sofa. It's enchanted.",
            "mild_success": "You manage a small drift on one cushion.",
            "mild_failure": "It's more sleet than snow.",
            "failure": "The snow melts into the sofa.",
            "critical_failure": "The freezer gives up entirely and you pay to have it repaired.",
            "effects": {"happiness": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Show it a film instead",
            "description": "Plenty of snow, none of it wet",
            "critical_success": "It's spellbound, now really likes you and you both have the cosiest night of the year.",
            "success": "It watches every flake. So do you.",
            "mild_success": "It enjoys it until the thaw at the end.",
            "mild_failure": "It talks through the whole thing in cold puffs.",
            "failure": "It can tell it's only the telly.",
            "critical_failure": "It climbs into the screen's frost and the picture's stuck on white.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
