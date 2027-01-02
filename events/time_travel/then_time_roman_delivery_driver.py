# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_time_roman_delivery_driver [time_travel/after_time_roman_delivery_driver.py]: draw_one_very_good_map on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_time_roman_delivery_driver, when "draw_one_very_good_map" went badly.

EVENT = {
    "id": "then_time_roman_delivery_driver",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_time_roman_delivery_driver",
        "option": "draw_one_very_good_map",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Inspector of Maps",
    "description": "**Your map for the Roman delivery drivers did not work out.** A very stern man in a plumed helmet has arrived from the depot's complaints department, with a ruler the length of a spear.",
    "options": [
        {
            "label": "Redraw it his way",
            "description": "Straight roads only",
            "critical_success": "Your new map is so straight that he sheds a tear and pays you a purse of coins a dealer is thrilled to buy.",
            "success": "He approves it with a small grunt.",
            "mild_success": "He likes everything except the bends. It is all bends.",
            "mild_failure": "He measures for two hours.",
            "failure": "He snaps your pencil and hands you a chisel.",
            "critical_failure": "Your straight road goes through your neighbour's fence, and the legion follows it.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Walk them there yourself",
            "description": "Follow the umbrella",
            "critical_success": "You march them there, singing loudly, arrive glowing and are saluted by all.",
            "success": "A brisk walk and every parcel delivered.",
            "mild_success": "You get most of them there.",
            "mild_failure": "He makes you march in step.",
            "failure": "You lose the back half at the bakery.",
            "critical_failure": "You lead thirty Romans into the duck pond.",
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Offer him a biscuit",
            "description": "Complaints are hungry work",
            "critical_success": "He's won over completely, tears up the complaint and tells splendid stories till dusk.",
            "success": "He softens. 'Just this once.'",
            "mild_success": "He eats it and complains more quietly.",
            "mild_failure": "He asks for the complaints form for biscuits.",
            "failure": "It's a pink wafer. He's offended.",
            "critical_failure": "He declares the tin a province and takes it with him.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"money": "-XS", "stress": "+S"},
            "conduct": "kind",
        },
    ],
}
