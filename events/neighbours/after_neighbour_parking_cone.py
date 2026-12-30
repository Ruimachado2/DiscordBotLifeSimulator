# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_parking_cone [neighbours/parking_cone.py]: put_out_your_own_cone on a loss (in 2 to 8 days)
# May book:
#   then_neighbour_parking_cone [neighbours/then_neighbour_parking_cone.py]: sit_beside_him_with_your_own_chair on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_parking_cone, when "put_out_your_own_cone" went badly.

EVENT = {
    "id": "after_neighbour_parking_cone",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_parking_cone",
        "option": "put_out_your_own_cone",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Out-coned",
    "description": "Putting out your own cone **did not win you the parking space**. Today your neighbour is in the road with a flask and a folding chair, apparently here for the long haul.",
    "options": [
        {
            "label": "Take him a slice of cake",
            "description": "Surrender, with icing.",
            "critical_success": "He melts entirely, folds up the chair and says the space is yours on weekends.",
            "success": "You share the cake and the feud ends.",
            "mild_success": "He takes the cake and moves the cone a foot.",
            "mild_failure": "He takes the cake and stays put.",
            "failure": "He is allergic to walnuts and offended by them.",
            "critical_failure": "He thinks it's a bribe and reports it, loudly, to the whole road.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Sit beside him with your own chair",
            "description": "Two can guard tarmac.",
            "critical_success": "By sunset you are old friends who have agreed to share the space.",
            "success": "An oddly pleasant afternoon, ending in a truce.",
            "mild_success": "You both get sunburn and agree on nothing.",
            "mild_failure": "His chair is better than yours.",
            "failure": "You nod off, and wake to find five cones around you.",
            "critical_failure": "A lorry hoots and you throw your tea over your lap and your phone.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write to the council",
            "description": "Let the professionals cone it out.",
            "critical_success": "The council removes every cone and paints a tidy bay for visitors. Glorious.",
            "success": "An official letter settles the matter.",
            "mild_success": "They send a leaflet about cones, and he reads it and relents, a bit.",
            "mild_failure": "They reply asking you to define 'cone'.",
            "failure": "A warden arrives and tickets your visitor.",
            "critical_failure": "The council fines you for unlicensed coning.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"critical_success": {"council": "+1"}},
        },
    ],
}
