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
    "description": "A postcard of a purple beach lands on your mat. 'Weather lovely, three suns, no hedges. We think often of Cherry Close. Back in August for the bin lid we left. Love, Znarf.' Mr Pemberton has had one too, and has already put on his army hat.",
    "options": [
        {
            "label": "Write back something friendly",
            "description": "Peace starts with a stamp.",
            "critical_failure": "Your card reads like an invitation. A beam from a spaceship arrives to check the spare room.",
            "failure": "Mr Pemberton catches it in the post and reads it out at the village hall to show you're up to something.",
            "mild_failure": "You can't find the price of a stamp to somewhere with three suns.",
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
            "label": "Get the street ready for August",
            "key": "rally_the_street_for_august",
            "description": "Never again. Or at least, ready.",
            "critical_failure": "The practice goes wrong and the gnome cannon breaks your own front window.",
            "failure": "Only you and the tea urn turn up.",
            "mild_failure": "The rota is agreed after four hours and then lost.",
            "mild_success": "Lots of people come. They check that the bunting flags aren't worn out.",
            "success": "The street is ready, fit and in good voice. You're made a captain.",
            "critical_success": "The practice is such fun that it becomes a fair every year, and you run the best stall.",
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
            "description": "Then they have no reason to come.",
            "critical_failure": "You post the wrong bin lid. Its owner is at your door within the hour, and in a mood.",
            "failure": "It comes back with a note saying you didn't pay enough to post it to the stars.",
            "mild_failure": "The post office makes you fill in a form saying why you're sending it.",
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
