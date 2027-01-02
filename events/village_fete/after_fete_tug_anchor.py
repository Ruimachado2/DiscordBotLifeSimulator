# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_tug_anchor [village_fete/tug_anchor.py]: dig_your_heels_in on a win (in 2 to 8 days)
# May book:
#   then_fete_tug_anchor [village_fete/then_fete_tug_anchor.py]: sit_down_to_pies_with_them on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fete_tug_anchor, when "dig_your_heels_in" went well.

EVENT = {
    "id": "after_fete_tug_anchor",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fete_tug_anchor",
        "option": "dig_your_heels_in",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Rematch",
    "description": "**You were at the back of the rope when your village won the tug of war**, and the next village has not taken it well. They've sent a formal challenge on a pie tin, and your team is looking at you.",
    "options": [
        {
            "label": "Be the anchor again",
            "key": "anchor_again",
            "description": "The village needs you.",
            "critical_success": "You don't budge, and afterwards both villages buy you lunch and call you the Oak.",
            "success": "Another win, and another round of squash.",
            "mild_success": "You hold on, sitting down, until they get hungry.",
            "mild_failure": "You slide a long way with great dignity.",
            "failure": "Your back reminds you of last time.",
            "critical_failure": "The rope snaps and you fly into the duck pond, still holding one end.",
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S", "stress": 15},
            "checks": {"fitness": 1, "health": 1},
        },
        {
            "label": "Train the whole team",
            "description": "Heels, everyone.",
            "critical_success": "Your drills turn them into a wall, and the other village gives up at the whistle.",
            "success": "They pull as one for the first time ever.",
            "mild_success": "They learn heels but not hands.",
            "mild_failure": "Half of them turn up and it rains.",
            "failure": "Your star puller strains a thumb.",
            "critical_failure": "They pull you, by mistake, for an hour.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Sit down to pies with them",
            "description": "Diplomacy, with gravy.",
            "critical_success": "You make a peace so tasty that the two villages will share the cup, and you get the best pie.",
            "success": "A friendly supper replaces the rematch.",
            "mild_success": "They agree, if you admit it was a lucky pull.",
            "mild_failure": "You eat too many and agree to everything.",
            "failure": "Your team thinks you care more about pies than winning.",
            "critical_failure": "You accidentally promise them your village green.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "conduct": "kind",
        },
    ],
}
