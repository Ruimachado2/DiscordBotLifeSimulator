# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_appliances_helping [factions/appliances_helping.py]: let_them_run_the_house on a win (in 2 to 8 days)
# --- End of story links ---

# Follows faction_appliances_helping, when "let_them_run_the_house" went well.

EVENT = {
    "id": "after_faction_appliances_helping",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "faction_appliances_helping",
        "option": "let_them_run_the_house",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Appliances Want an Outing",
    "description": "You **let the appliances run the house**, and they've done it well. Now the fridge has spelled a request in magnets: they have never had a picnic, and they've heard it's what people do when the chores are done.",
    "options": [
        {
            "label": "Take them on a picnic",
            "description": "Bring a very long extension lead.",
            "critical_success": "The kettle sings, the fridge chills the lemonade, and it's the finest afternoon you can remember.",
            "success": "A happy, humming afternoon on the grass.",
            "mild_success": "Only the toaster and the whisk make it past the gate, but they love it.",
            "mild_failure": "There's nowhere to plug anything in.",
            "failure": "The hoover picnics on everyone else's crumbs.",
            "critical_failure": "It rains, and there's a lot of fizzing and one repair bill.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"appliances": "+1"}},
        },
        {
            "label": "Hold it in the kitchen",
            "description": "Same picnic, shorter walk.",
            "critical_success": "They're so pleased with the rug on the kitchen floor that they spring-clean in your honour.",
            "success": "A very good indoor picnic. The fridge is moved.",
            "mild_success": "Pleasant enough, though the washing machine wants to see actual grass.",
            "mild_failure": "The ants are invited by mistake.",
            "failure": "The washing machine sulks on the spin cycle.",
            "critical_failure": "The blender gets too excited and splashes food all over the walls.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Explain you have plans",
            "description": "Another time, perhaps.",
            "critical_success": "They understand completely, and pack you a splendid lunch to take with you.",
            "success": "The fridge spells OK, with a smiley.",
            "mild_success": "The fridge spells FINE, without one.",
            "mild_failure": "Your tea arrives lukewarm all day.",
            "failure": "The iron leaves a shape on your best shirt.",
            "critical_failure": "They have the picnic without you, in your bed.",
            "effects": {"stress": "-XS", "happiness": "+XS"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"appliances": "-1"}},
        },
    ],
}
