# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_duvet_day [depression/after_duvet_day.py]: stay_in_bed on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Duvet Wins

EVENT = {
    "id": "duvet_day",
    "conditions": {"flags": ["depressed"]},
    "weight": 2,
    "title": "The Duvet Wins",
    "description": (
        "The alarm went off an hour ago. You've been staring at the "
        "ceiling since. Getting up feels like climbing a mountain in "
        "wet socks, and the duvet is very warm.\n\n"
        "What now?"
    ),
    "options": [
        {
            "label": "Stay in bed",
            "description": "Just today. The world can wait.",
            "critical_success": "You sleep, properly, for the first time in weeks. You wake at noon feeling almost human and eat toast in bed like royalty.",
            "success": "A slow day under the covers. You don't fix anything, but you don't feel worse either.",
            "mild_success": "You rest, on and off, between spells of looking at your phone. It's something.",
            "mild_failure": "You stay in bed but can't switch your head off. The ceiling has never been so interesting.",
            "failure": "The day slips away and the guilt about it slips in.",
            "critical_failure": "You wake at 6 p.m., the curtains still shut, and can't tell what day it is. It feels like the whole week has gone.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "fitness": "-XS"},
        },
        {
            "label": "One small win: a shower",
            "description": "Not the whole day. Just a shower.",
            "critical_success": "The shower turns into clean clothes, a walk to the shop and a coffee in the sun. One small win becomes five.",
            "success": "Hot water, clean hair, a fresh T-shirt. A tiny victory, and it counts.",
            "mild_success": "You make it to the shower. Then back to bed, but with clean hair, which is a start.",
            "mild_failure": "You get as far as sitting on the edge of the bed and call it a draw.",
            "failure": "You can't face it today. Maybe tomorrow.",
            "critical_failure": "You finally get in the shower and the hot water runs out straight away. You go back to bed, damp and defeated.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "sets": {"gloom": "-2"},
            "failure_effects": {"happiness": "-XS"},
        },
        {
            "label": "Call in sick",
            "description": "Be honest with work, or at least half honest.",
            "critical_success": "Your manager tells you to take the week, no questions asked, and mentions the company has free counselling. You book a session.",
            "success": "Work is understanding. A day off without the dread of explaining yourself.",
            "mild_success": "Work says fine, in a tone you'll be replaying all day. Still, you rest.",
            "mild_failure": "Your manager asks for 'a quick call' about it. The day off is mostly spent dreading Monday.",
            "failure": "The call goes badly and you spend the day worrying about your job.",
            "critical_failure": "You call in sick, then bump into your boss at the corner shop in your pyjamas, holding three family-size bags of crisps.",
            "conditions": {"flags": ["has_job"]},
            "checks": {"social": 1},
            "effects": {"stress": "-M", "money": "-XS"},
        },
        {
            "label": "Drag yourself out anyway",
            "description": "Feet on the floor. Out the door. Somehow.",
            "critical_success": "You force yourself out and the day surprises you: sunshine, a kind stranger, a dog that picks you out of a crowd. You come home feeling happier.",
            "success": "It's hard, but you get out, and being among people helps more than you expected.",
            "mild_success": "You get out and get through it. Not great, but you went, and that matters.",
            "mild_failure": "You make it as far as the bus stop, then turn back. You're very tired and a bit low about it.",
            "failure": "You push yourself out and spend the day with no energy left. Everything feels heavier by the evening.",
            "critical_failure": "You drag yourself out, it pours with rain, you miss the bus and walk home soaked. The duvet was right all along.",
            "difficulty": "hard",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "+S"},
            "sets": {"gloom": "-3"},
            "failure_sets": {"gloom": "+1"},
            "failure_effects": {"happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {"pets": {"min": 1}},
                    "success": "{pet} insists, with a long, hard stare. Outside, it helps more than you expected.",
                    "mild_success": "{pet} gets you as far as the corner, and the corner counts.",
                    "failure": "{pet} nags you out of the door and you spend the day with no energy left.",
                }
            ],
        },
        {
            "label": "Get up for Biscuit",
            "description": "He'll be at the fence about now.",
            "critical_success": "He is at the fence, and so delighted that you laugh out loud in your dressing gown. An hour later you're both muddy and you've had breakfast.",
            "success": "A walk round the block in your pyjama bottoms. Biscuit doesn't judge. The day has started.",
            "mild_success": "You only get as far as the fence, and scratch his ears. It counts.",
            "mild_failure": "He isn't there today. You stand in the garden for a bit and go back in.",
            "failure": "You make it to the door and no further, and feel you've let a dog down.",
            "critical_failure": "You trip on the stairs getting up in a hurry, and that's you back in bed, sore.",
            "conditions": {
                "happened": [
                    {
                        "event": "depression_dog_next_door",
                        "option": "take_biscuit_to_the_park",
                        "outcome": "win",
                    }
                ]
            },
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"gloom": "-3"},
        },
        {
            "label": "Go and get your free haircut",
            "key": "go_and_claim_your_free_trim",
            "description": "The barber did say.",
            "critical_success": "An hour of warm towels and gentle chat. You walk home the long way, looking in windows.",
            "success": "You get up, get washed and get your hair cut. You feel like a person.",
            "mild_success": "He does half before you want to go home. Half is something.",
            "mild_failure": "You reach the door and turn back.",
            "failure": "He's shut, and you stand there in your slippers.",
            "critical_failure": "You doze in the chair and wake with a style you can't bear.",
            "conditions": {
                "happened": [
                    {
                        "event": "hair_sign_writer",
                        "option": "ask_for_payment_in_haircuts",
                        "outcome": "big_win",
                    }
                ]
            },
            "effects": {"happiness": "+S"},
            "sets": {"gloom": "-3"},
        },
    ],
}
