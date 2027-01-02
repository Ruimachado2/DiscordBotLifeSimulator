# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_last_crisps [pub_life/last_crisps.py]: open_it_flat_to_share on a win (in 4 to 12 days)
# --- End of story links ---

# The Man in Hi-Vis

EVENT = {
    "id": "pub_hi_vis_favour",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Man in Hi-Vis",
    "description": "The man you shared the last crisps with is at your door, still in his bright yellow jacket, holding a traffic cone. Sharing a packet makes you friends for life, he says, and he needs help.",
    "after": {
        "event": "pub_last_crisps",
        "option": "open_it_flat_to_share",
        "outcome": "win",
        "in_days": [
            4,
            12,
        ],
    },
    "options": [
        {
            "label": "Help him hold the sign",
            "conduct": "kind",
            "description": "Stop. Go. Stop.",
            "critical_success": "Traffic has never moved so well. His boss pays you a day's wage and says you can hold it any time you like.",
            "success": "A pleasant day outdoors and some cash in hand.",
            "mild_success": "You get stop and go muddled only twice.",
            "mild_failure": "You show both sides at once.",
            "failure": "A queue forms back to the next county.",
            "critical_failure": "You wave Mayor {mayor}'s car into the hole.",
            "effects": {
                "fitness": "+S",
                "money": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"critical_failure": {"council": "-2"}},
        },
        {
            "label": "Lend him your sofa",
            "description": "Only for one night.",
            "critical_success": "He mends everything you own while you sleep and leaves a packet of crisps on the pillow.",
            "success": "A tidy guest. He leaves a voucher and a warm feeling.",
            "mild_success": "He stays three nights but washes up.",
            "mild_failure": "He brings the cones in with him.",
            "failure": "He snores in a way that sets off car alarms.",
            "critical_failure": "He has put traffic cones all round your front door.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Offer him a fresh packet",
            "description": "And close the door.",
            "critical_success": "He is so touched he repaints the white line outside your house, freehand, in a heart.",
            "success": "He accepts it and says you owe him nothing more.",
            "mild_success": "He takes it, but it's not the same.",
            "mild_failure": "It's the wrong flavour.",
            "failure": "He eats it on your step, looking hurt, very slowly.",
            "critical_failure": "The roadworks outside your house begin the next morning, with no end date.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
