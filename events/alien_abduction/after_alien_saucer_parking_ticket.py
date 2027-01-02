# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_saucer_parking_ticket [alien_abduction/saucer_parking_ticket.py]: add_a_second_ticket on a win (in 2 to 8 days)
# May book:
#   then_alien_saucer_parking_ticket [alien_abduction/then_alien_saucer_parking_ticket.py]: send_them_to_the_council on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows alien_saucer_parking_ticket, when "add_a_second_ticket" went well.

EVENT = {
    "id": "after_alien_saucer_parking_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_saucer_parking_ticket",
        "option": "add_a_second_ticket",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Traffic Warden of the Skies",
    "description": "Your **stern little ticket on that saucer** worked a treat, and news travels. This morning three more saucers are queuing politely by your gate, asking to be told off properly.",
    "options": [
        {
            "label": "Start ticketing",
            "description": "Bring a pad and a serious face",
            "critical_success": "You issue tickets with such flair that the fleet tips you handsomely and salutes.",
            "success": "Each one accepts its ticket with a grateful wobble and settles up.",
            "mild_success": "You get through two before your pen dies.",
            "mild_failure": "They dispute every line, at length, in chirps.",
            "failure": "You ticket one that turns out to be an ambassador.",
            "critical_failure": "They give you a ticket for giving tickets without permission, and it's a very big one.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Send them to the council",
            "description": "This is surely somebody's department",
            "critical_success": "The council is delighted to have a whole new sky to fine, and sends you a commendation.",
            "success": "A man from the council comes out with a clipboard and deals with it calmly.",
            "mild_success": "The saucers go off to queue at the town hall, slowly.",
            "mild_failure": "The council says parking in the air is not their job until April.",
            "failure": "The saucers come back with a form that only you can sign.",
            "critical_failure": "The council decides you're the new landing officer and there is no leaving.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {
                "critical_success": {"council": "+1"},
                "success": {"council": "+1"},
                "failure": {"council": "-1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Offer them the church car park",
            "description": "A firm but helpful word",
            "critical_success": "They fit perfectly, and the church has its biggest Sunday crowd in years. A thank-you hamper arrives for you.",
            "success": "Off they go, neatly, between the white lines.",
            "mild_success": "Two fit. The third circles hopefully.",
            "mild_failure": "They park across the church gate and a christening has to go round.",
            "failure": "They think you meant the duck pond.",
            "critical_failure": "A tractor beam takes your gate with it as they reverse out.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
