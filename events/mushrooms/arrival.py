# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   activity_trips [activities/trips_abroad.py]: nap_in_the_mushroom_ring (next day)
#   shroom_ring [mushrooms/mushroom_ring.py]: eat_the_purple_one, give_each_head_its_own_mushroom (next day)
# May book:
#   shroom_custard_ferry [mushrooms/custard_ferry.py]: any option on a win (next day)
#   shroom_sock_court [mushrooms/sock_court.py]: any option on a loss (next day)
# --- End of story links ---

# The first card of the toadstool dream. A success leads to the custard
# ferry, a failure to the Court of Odd Socks.

FERRY = {"event": "shroom_custard_ferry", "in_days": 1}
COURT = {"event": "shroom_sock_court", "in_days": 1}

EVENT = {
    "id": "shroom_arrival",
    "title": "Auntie Spore",
    "place": "toadstool_dream",
    "followup_only": True,
    "description": (
        "The sky is the colour of blackcurrant jelly and it has opinions. In a rocking chair "
        "under it sits an enormous mushroom in half-moon glasses, knitting a scarf that goes "
        "over the horizon.\n\n"
        "'There you are,' she says. 'It's your Auntie Spore. You've grown. You'll be wanting "
        "the way home, and only His Dampness, the Grand Cap, knows it.'"
    ),
    "options": [
        {
            "label": "Say 'Hello, Auntie'",
            "description": "You definitely don't have an Auntie Spore. Be polite anyway.",
            "critical_success": "She's so touched she wraps you in a yard of scarf and marks the best road on it in purple wool.",
            "success": "She pats your cheek with something soft and points you towards the custard river.",
            "mild_success": "She accepts this, though she calls you Kevin twice before pointing to the river.",
            "mild_failure": "'You don't sound sure,' she sniffs, and sends you the long way, past the laundry.",
            "failure": "'Liar,' says Auntie Spore fondly, and rings a little bell. Some socks arrive to arrest you.",
            "critical_failure": "You call her Grandma. The whole sky gasps. The socks are already on their way.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "followup": FERRY,
            "failure_followup": COURT,
        },
        {
            "label": "Help with the knitting",
            "conduct": "kind",
            "description": "That scarf isn't going to finish itself. Or is it?",
            "critical_success": "Your needles blur. You knit a whole hill and a small bridge, which takes you straight to the river.",
            "success": "You add a very respectable stripe. Auntie Spore sends you off to the river with a biscuit.",
            "mild_success": "You add a lumpy bit. She calls it 'characterful' and waves you towards the river.",
            "mild_failure": "You drop a stitch and somewhere a cloud falls down. Laundry officials are called.",
            "failure": "You knit your own sleeves into the scarf and are dragged off to court with it.",
            "critical_failure": "You unravel three miles of scarf. It was holding up the afternoon. You're arrested at once.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "followup": FERRY,
            "failure_followup": COURT,
        },
        {
            "label": "Run for it",
            "description": "Pick a direction. Any of the nine.",
            "critical_success": "You run so beautifully that the ground applauds, and it carries you to the river like a travelator.",
            "success": "You sprint through a field of giant buttons and arrive, puffing, at a river.",
            "mild_success": "You run in a circle, then a slightly better circle, and find the river.",
            "mild_failure": "You run for an hour and end up in an enormous laundry basket. Its owners want a word.",
            "failure": "The ground runs the other way, delivering you to a courtroom made of laundry.",
            "critical_failure": "You trip over the horizon and land in the dock. The socks are delighted.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "followup": FERRY,
            "failure_followup": COURT,
        },
    ],
}
