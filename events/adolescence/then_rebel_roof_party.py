# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_rebel_roof_party [adolescence/after_rebel_roof_party.py]: throw_a_ground_floor_party on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_rebel_roof_party, when "throw_a_ground_floor_party" went badly.

EVENT = {
    "id": "then_rebel_roof_party",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_rebel_roof_party",
        "option": "throw_a_ground_floor_party",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Three Bowls of Crisps",
    "description": "Your **ground-floor party** did not go to plan, and you're left with three enormous bowls of crisps. They're going soft and looking at you.",
    "options": [
        {
            "label": "Throw a second, smaller party",
            "description": "Two chairs, one song and no ambitions.",
            "critical_success": "It's perfect. Just the right people turn up and talk until late with their feet firmly on the floor.",
            "success": "A small, cosy evening. The crisps go and so does your gloom.",
            "mild_success": "It's pleasant, though one bowl survives.",
            "mild_failure": "One person comes, eats the crisps and leaves.",
            "failure": "Nobody comes. You dance with a cushion.",
            "critical_failure": "The one guest asks where the ladder is.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Take them to the green",
            "description": "Hand them round to whoever happens to be about.",
            "critical_success": "People crowd round you, kindly. By sunset they are calling you the Crisp Hero, which is better than the other name.",
            "success": "People dig in and chat. People like you a bit more again.",
            "mild_success": "The crisps are accepted, with a comment about their softness.",
            "mild_failure": "A goose takes a bowl. The whole bowl.",
            "failure": "The wind takes most of them across the green.",
            "critical_failure": "You're asked to pick up every last one.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Eat the lot yourself",
            "description": "It's a tough job. Somebody must.",
            "critical_success": "You eat them in front of your favourite programme and feel entirely healed.",
            "success": "A greedy, glorious evening.",
            "mild_success": "Good for two bowls. The third is a chore.",
            "mild_failure": "You feel as salty and soft as a bag of crisps yourself.",
            "failure": "You can't face a salty thing and it's only Tuesday.",
            "critical_failure": "You're found asleep in a bowl.",
            "effects": {"happiness": "+S", "stress": "-S", "health": "-XS"},
            "failure_effects": {"health": -15},
        },
    ],
}
