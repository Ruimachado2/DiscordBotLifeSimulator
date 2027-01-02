# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   services_food_court [galactic_services/food_court.py]: take_a_takeaway_run_to_earth on a win (in 5 to 14 days)
#   services_freezer_aisle [galactic_services/freezer_aisle.py]: borrow_the_delivery_saucer on a win (in 5 to 14 days)
#   services_odd_job [galactic_services/night_shift.py]: offer_to_move_the_abandoned_saucer on a win (in 5 to 14 days)
#   services_shuttle_home [galactic_services/shuttle_home.py]: any option on a win (in 5 to 14 days)
# --- End of story links ---

# Follows getting home from Galactic Services: somebody there still thinks of you.

EVENT = {
    "id": "services_postcard_from_pump_pump",
    "title": "Pump-Pump Misses You",
    "description": "A small saucer drops a postcard through your letterbox and leaves before you can speak. On the front: the mascot Pump-Pump, waving. On the back: 'You've been gone ages! Or ten minutes, we can't tell. We've saved your seat in the food court. PS you left something.'",
    "once": True,
    "conditions": {"flags": ["escaped_galactic_services"]},
    "after": [
        {"event": "services_shuttle_home", "outcome": "win", "in_days": [5, 14]},
        {
            "event": "services_food_court",
            "outcome": "win",
            "in_days": [5, 14],
            "option": "take_a_takeaway_run_to_earth",
        },
        {
            "event": "services_freezer_aisle",
            "outcome": "win",
            "in_days": [5, 14],
            "option": "borrow_the_delivery_saucer",
        },
        {
            "event": "services_odd_job",
            "outcome": "win",
            "in_days": [5, 14],
            "option": "offer_to_move_the_abandoned_saucer",
        },
    ],
    "options": [
        {
            "label": "Ask what you left",
            "description": "Being nosy has got you into enough trouble.",
            "critical_success": "A parcel arrives: your own lost umbrella, forty others and a small planet in a carrier bag, which you're told is yours now. It has a lovely sunrise.",
            "success": "It's your other glove. It comes with a free coffee voucher that, amazingly, works at the corner shop.",
            "mild_success": "It's half a sandwich. They kept it cold at absolute zero.",
            "mild_failure": "It's a bill for the toilets.",
            "failure": "What you left was a form. It's due.",
            "critical_failure": "What you left was 'a good impression', and they'd like to come and get some more. A coachload.",
            "effects": {"happiness": "+M", "money": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"mild_failure": "-XS", "failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Send a postcard back",
            "description": "One with a roundabout on.",
            "critical_success": "Your postcard goes up on the Rewards Desk for all to see. A queue forms just to read it.",
            "success": "You write 'all well, weather normal'. It's the most exotic thing they've had all year.",
            "mild_success": "You send it second class. It'll arrive in nine hundred years.",
            "mild_failure": "You have no stamp for that distance.",
            "failure": "The reply is forty leaflets.",
            "critical_failure": "Your postcard is taken as a booking. A shuttle waits outside, honking.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Put it on the fridge",
            "description": "Proof, if anyone ever doubts you.",
            "critical_success": "Every time you see it, the little mascot waves, and your own kitchen has never felt so good to be in.",
            "success": "It looks nice next to the takeaway menus. You smile at it now and then.",
            "mild_success": "It keeps playing the jingle when the fridge door shuts.",
            "mild_failure": "Visitors ask questions you'd rather not answer.",
            "failure": "The fridge develops a queue.",
            "critical_failure": "The fridge is now set to absolute zero. So is the milk.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
