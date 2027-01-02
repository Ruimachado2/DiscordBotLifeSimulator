# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   car_mot [car/car_mot.py]: any option on a loss (in 2 days)
#   car_noise [car/car_noise.py]: any option on a loss (in 2 days)
# --- End of story links ---

# The mechanic's verdict, a couple of days after trouble starts.

EVENT = {
    "id": "car_verdict",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "item_car",
            "disaster_car",
        ],
    },
    "followup_only": True,
    "weight": 1,
    "title": "The Mechanic's Verdict",
    "description": "The mechanic walks round your car, then round it again. He makes a long, worried hissing noise through his teeth for almost a minute. 'Who's been looking after this?' he asks.",
    "options": [
        {
            "label": "Pay for the proper repair",
            "description": "New parts, real ones.",
            "critical_success": "Fixed, washed and vacuumed, and he found your lost glove.",
            "success": "Fixed. It sounds as happy as a cat.",
            "mild_success": "He fixes it, mostly. There's a new, smaller noise, and he says that just gives the car 'character'.",
            "mild_failure": "The part is on a boat. The car waits, and worsens.",
            "failure": "He fits the part. It's the wrong part. It's getting worse.",
            "critical_failure": "Halfway through he finds there's no part for this anywhere on earth. The car is written off, and you still pay for his time.",
            "effects": {
                "money": "-L",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "-disaster_car",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_car",
                ],
            },
            "critical_failure_sets": {
                "flags": [
                    "-item_car",
                ],
            },
        },
        {
            "label": "Ask your cousin's friend",
            "key": "ask_your_cousin_s_mate",
            "description": "He has a driveway and a spanner.",
            "critical_success": "He's secretly brilliant. It runs better than the day it was built.",
            "success": "Sorted, cheaply, in an afternoon.",
            "mild_success": "He fixes it with a part off a lawnmower.",
            "mild_failure": "He says he'll pop round Tuesday. He doesn't say which.",
            "failure": "He hits it with the spanner. It gets worse.",
            "critical_failure": "He takes the engine out and can't remember where it went. The car is scrap.",
            "effects": {
                "money": "-S",
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": [
                    "-disaster_car",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_car",
                ],
            },
            "critical_failure_sets": {
                "flags": [
                    "-item_car",
                ],
            },
        },
        {
            "label": "Sell it for scrap",
            "description": "Know when to let go.",
            "critical_success": "A collector wants exactly that model, noise and all.",
            "success": "A good price. He didn't hear the noise.",
            "mild_success": "A fair price for a tired car. You watch it leave.",
            "mild_failure": "It sells for less than the petrol left in it.",
            "failure": "He offers so little you have to ask him to repeat it. It goes.",
            "critical_failure": "The scrap man charges you to take it away.",
            "effects": {
                "stress": "-M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "money_gained": {
                "mild_failure": "+XS",
                "failure": "+XS",
                "mild_success": "+S",
                "success": "+M",
                "critical_success": "+XL",
            },
            "choice_sets": {
                "flags": [
                    "-item_car",
                    "-disaster_car",
                ],
            },
        },
        {
            "label": "Ask Big Sue",
            "description": "She mends everything.",
            "critical_success": "Mended, and it does forty more miles to the gallon.",
            "success": "Mended, for a cup of tea.",
            "mild_success": "Mended. It now only starts if you compliment it.",
            "mild_failure": "She mends the radio and forgets the rest.",
            "failure": "'Not today,' says Big Sue, and the noise agrees.",
            "critical_failure": "Big Sue mends it so hard it only drives to her house. You give up and leave it there for good.",
            "effects": {
                "social": "+S",
            },
            "conditions": {
                "cast": {
                    "fixer": "met",
                },
            },
            "sets": {
                "flags": [
                    "-disaster_car",
                ],
            },
            "failure_sets": {
                "flags": [
                    "spread_car",
                ],
            },
            "critical_failure_sets": {
                "flags": [
                    "-item_car",
                ],
            },
        },
    ],
}
