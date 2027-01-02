# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   car_verdict [car/car_verdict.py]: any option on a loss (in 2 days), if its conditions hold
# --- End of story links ---

# The yearly test.

EVENT = {
    "id": "car_mot",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "item_car",
            "-disaster_car",
        ],
    },
    "title": "The MOT",
    "description": "It's time for your car's yearly safety test, the MOT. The tester has a clipboard, a torch and the face of someone who has never passed anything first time.",
    "options": [
        {
            "label": "Take it in as it is",
            "description": "Honest. Risky.",
            "critical_success": "It passes so well the tester asks to take a photograph.",
            "success": "It passes. The tester looks disappointed.",
            "mild_success": "It passes, with a page of warnings that you fold very small.",
            "mild_failure": "It fails on one bulb and something underneath that the tester won't describe.",
            "failure": "It fails. The list carries on over the page.",
            "critical_failure": "It fails on forty-one points, including 'general attitude'.",
            "effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "disaster_car",
                ],
            },
            "failure_followup": {
                "event": "car_verdict",
                "in_days": 2,
            },
        },
        {
            "label": "Get it serviced first",
            "description": "Pay now, worry less.",
            "critical_success": "It passes, and they find twenty pounds down the seat.",
            "success": "Serviced, passed and smelling faintly of pine.",
            "mild_success": "It passes after two visits and a lot of unhappy noises.",
            "mild_failure": "It fails anyway, but more politely.",
            "failure": "The service costs a fortune and it still fails.",
            "critical_failure": "The service breaks something that worked. Then it fails on it.",
            "effects": {
                "money": "-M",
                "stress": "-S",
            },
            "checks": {
                "money": 1,
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_sets": {
                "flags": [
                    "disaster_car",
                ],
            },
            "failure_followup": {
                "event": "car_verdict",
                "in_days": 2,
            },
        },
        {
            "label": "Bring the tester biscuits",
            "description": "The good ones.",
            "critical_success": "He passes it, services it and gives you the rest of the packet back.",
            "success": "He passes it and asks where you got the biscuits.",
            "mild_success": "He passes it, looking at the ceiling the whole time.",
            "mild_failure": "He fails it, but says nice things about the biscuits.",
            "failure": "He eats the biscuits and fails it through the crumbs.",
            "critical_failure": "He takes it as an insult and tests everything twice.",
            "effects": {
                "money": "-XS",
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "failure_sets": {
                "flags": [
                    "disaster_car",
                ],
            },
            "failure_followup": {
                "event": "car_verdict",
                "in_days": 2,
            },
        },
    ],
}
