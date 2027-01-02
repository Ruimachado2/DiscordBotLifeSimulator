# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   trip_crew [roundabout_expedition/trip_crew.py]: any option except leave_it_alone (next day)
# --- End of story links ---

# The Roundabout Expedition, part one: the council wants somebody to walk
# to the middle of the old ring road roundabout. Going leads to trip_crew.

EVENT = {
    "id": "trip_nobody_has_seen_the_middle",
    "title": "Nobody Has Seen the Middle",
    "description": "There's a notice on the library door.\n\n'WANTED: one (1) person to walk to the middle of the old ring road roundabout. It hasn't been mown since 1983. The mowing team hasn't been seen since 1983 either. Bring strong shoes.'\n\nYou've been round it a hundred times. You've never once thought about what's in it. Now you can't stop.",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "weight": 1.5,
    "faction": "council",
    "options": [
        {
            "label": "Sign up as leader",
            "description": "You own shoes.",
            "critical_success": "The librarian salutes. She has been waiting since 1983 for somebody to sign that. You're the leader.",
            "success": "The librarian stamps your hand. You're the leader, and it won't wash off.",
            "mild_success": "There's no queue. You're the leader.",
            "mild_failure": "The pen runs out. You're entered in the records as 'Lea'. You're in charge anyway.",
            "failure": "You sign with a flourish that goes off the notice and up the door. You're the leader, and you owe the library a door.",
            "critical_failure": "You sign your name, your address and, by mistake, a petition against roundabouts. You're still the leader.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "failure": "-XS",
            },
        },
        {
            "label": "Go, but ask for expenses",
            "description": "Boots. Flask. Danger money.",
            "critical_success": "There's been a roundabout fund since 1983, and nobody's touched it. You're going, in excellent boots.",
            "success": "You're given boot money and a small amount for 'peril'. You're going.",
            "mild_success": "They can only pay for your bus fare, and the bus just goes round it. You're going.",
            "mild_failure": "You're allowed one flask, on loan, with a deposit. You're going.",
            "failure": "Your claim is refused on the grounds that it's 'only over there'. You're going anyway.",
            "critical_failure": "The council gives you a form to claim for the forms. You're going, at your own expense.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-XS",
                "mild_failure": "-XS",
            },
        },
        {
            "label": "Look at it from a bridge first",
            "description": "Have a careful look first.",
            "critical_success": "Right in the middle, for a second, something flashes. It looks like a window being closed. You're going, obviously.",
            "success": "There's a lighter patch right in the middle. You draw it in your notebook, twice. You're going.",
            "mild_success": "You can make out some trees, and behind those, trees. You're going.",
            "mild_failure": "It's very green and very big. You've learnt nothing else. You're going.",
            "failure": "You stare at it for an hour. A tree seems to be nearer than before. You're going, and you wish you hadn't looked.",
            "critical_failure": "You drop your map off the bridge. It lands in the roundabout. Now you have to go.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Leave it alone",
            "description": "Some places want to be driven round.",
            "critical_success": "You nod to it on the way past. Every light on the ring road goes green for you, all the way home.",
            "success": "You leave it alone, and feel oddly certain that it's grateful.",
            "mild_success": "You leave it alone. Somebody else can wonder.",
            "mild_failure": "You leave it alone, and take the long way round to the shops from now on.",
            "failure": "You leave it alone. It's in your dreams by Thursday, a little closer each night.",
            "critical_failure": "Your bus home misses its exit and goes round it for forty minutes. It feels personal.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-S",
                "happiness": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
