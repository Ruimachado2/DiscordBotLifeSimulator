# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_street_wins [street_war/war_street_wins.py]: any option (in 8 to 20 days)
# --- End of story links ---

# After the saucer leaves: the small print said they'd be back.

EVENT = {
    "id": "neighbour_znarf_postcard",
    "title": "Wish You Were Here",
    "conditions": {
        "flags": [
            "war_street_won",
        ],
    },
    "after": {
        "event": "war_street_wins",
        "in_days": [
            8,
            20,
        ],
    },
    "description": "A postcard of a purple beach lands on your mat. 'Weather lovely, three suns, no hedges. We think often of Cherry Close. Back in August for the bin lid we left. Love, Znarf.' Mr Pemberton has had one too, and is already in his beret.",
    "options": [
        {
            "label": "Write back something friendly",
            "description": "Peace starts with a stamp.",
            "critical_failure": "Your card reads as an invitation. A tractor beam arrives to check the spare room.",
            "failure": "Mr Pemberton intercepts it and reads it out at the village hall as evidence.",
            "mild_failure": "You can't find the postage rate for three suns.",
            "mild_success": "You send a picture of the swan. It seems the right thing.",
            "success": "Znarf writes again, warmly. It's nice to have a pen friend with three hands.",
            "critical_success": "Znarf sends a parcel of purple sweets and a voucher that the bank, somehow, accepts.",
            "money_gained": {"critical_success": "+S"},
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Rally the street for August",
            "description": "Never again. Or at least, ready.",
            "critical_failure": "The drill goes wrong and the gnome cannon takes out your own front window.",
            "failure": "Only you and the tea urn turn up.",
            "mild_failure": "The rota is agreed after four hours and then lost.",
            "mild_success": "A decent turnout. The bunting is checked for wear.",
            "success": "The street is ready, fit and in good voice. You're made a captain.",
            "critical_success": "The drill is such fun that it becomes an annual fête, and you run the best stall.",
            "checks": {
                "fitness": 1,
                "social": 1,
            },
            "effects": {
                "fitness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Post them their bin lid",
            "description": "Remove the excuse.",
            "critical_failure": "You post the wrong bin lid. Its owner is at your door within the hour, and in a mood.",
            "failure": "It comes back marked 'insufficient postage to the stars'.",
            "mild_failure": "The post office makes you fill in a form about intent.",
            "mild_success": "It goes. You hear nothing, which is perfect.",
            "success": "A thank-you arrives. August is cancelled.",
            "critical_success": "Znarf is so touched he sends back a bin that empties itself.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
    "once": True,
}
