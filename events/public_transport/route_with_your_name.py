# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_new_driver [public_transport/new_driver.py]: guide on a win (in 3 days)
# --- End of story links ---

# Route Seven B

EVENT = {
    "id": "bus_route_with_your_name",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Route Seven B",
    "description": "A letter arrives from the bus company. The new driver still follows your directions exactly, including the bit where you waved at a cat in a window.\n\nThey would like to make it official and name the route after you.",
    "after": {
        "event": "bus_new_driver",
        "option": "guide",
        "outcome": "win",
        "in_days": 3,
    },
    "options": [
        {
            "label": "Cut the ribbon",
            "description": "Wear something smart.",
            "critical_success": "A brass band, a mayor and a bus with your face on the side. Drivers salute you for life.",
            "success": "The ceremony is short and lovely, and you get a free pass for a month, which you put to use.",
            "mild_success": "Three people and a dog attend. It's still your name on the sign.",
            "mild_failure": "The sign spells your name wrong. Mayor {mayor} reads it out that way with confidence.",
            "failure": "The ribbon is elastic and the scissors are safety ones. The crowd drifts off.",
            "critical_failure": "The ribbon trips Mayor {mayor} into the bus. Your name is now a local word for a mishap.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_gained": {
                "success": "+XS",
            },
            "standing": {"critical_failure": {"council": "-1"}},
            "critical_success_sets": {
                "rep": {
                    "council": "+1",
                },
            },
        },
        {
            "label": "Demand a better route",
            "description": "Past a bakery, at least.",
            "critical_success": "They redraw it to pass two bakeries and a bench with a view. The town calls you a visionary.",
            "success": "They add a stop outside the bakery. The baker sends round a bag of rolls.",
            "mild_success": "They add a stop near the bakery, on the wrong side of a dual carriageway.",
            "mild_failure": "They agree to consider it at the next meeting, which is in nine years.",
            "failure": "They add twelve stops and every passenger blames you by name, which is easy, as it's on the bus.",
            "critical_failure": "The route is cancelled. A small crowd with shopping trolleys would like to discuss it.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "social": "-M",
                "stress": "+S",
            },
            "critical_failure_sets": {
                "rep": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "Ask for it in cash instead",
            "description": "Fame doesn't buy buns.",
            "critical_success": "The company mistakes you for a consultant and sends a very generous sum.",
            "success": "They send a modest but real payment for your services as a navigator.",
            "mild_success": "They send a book of vouchers, some still in date, and you swap a few for money.",
            "mild_failure": "They send a mug with a bus on it. The handle comes off.",
            "failure": "They send a polite no, and name the route after someone else.",
            "critical_failure": "They reply with an invoice for the Isle of Wight map.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+XS",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
