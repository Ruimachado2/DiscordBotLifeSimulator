# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   twilight_hearing_aid_signals [twilight/hearing_aid_signals.py]: answer_the_taxi_call on a win (in 3 to 8 days)
# --- End of story links ---

# Days after answering the taxi call: car forty-one wants to say thank you.

EVENT = {
    "id": "twilight_car_forty_one",
    "stages": ["senior"],
    "once": True,
    "after": {
        "event": "twilight_hearing_aid_signals",
        "option": "answer_the_taxi_call",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "title": "Car Forty-One",
    "description": "A taxi draws up, all the way from Doncaster. 'Car forty-one,' says the driver, in the voice from behind your left ear. 'Dispatch says you're one of us now. Where to?'",
    "options": [
        {
            "label": "To the seaside, please",
            "description": "The taxi company pays.",
            "critical_success": "The meter stays at nothing all day. You eat chips on the front while car forty-one tells you everyone's business.",
            "success": "A splendid run to the coast, with the radio narrating the whole of Doncaster.",
            "mild_success": "He gets you to a seaside of sorts: a boating lake.",
            "mild_failure": "The meter, it turns out, was running.",
            "failure": "He gets a call and leaves you at a motorway services with your coat.",
            "critical_failure": "He takes you to Doncaster.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "money_lost": {"mild_failure": "-S"},
        },
        {
            "label": "Take a job on the radio",
            "description": "Dispatching, from your own armchair.",
            "critical_success": "You're a natural. No car in Doncaster has ever been so happy, and they send another fruit basket, with wages in it.",
            "success": "You guide three cars to the Co-op without incident. There's pocket money in it.",
            "mild_success": "You send two cars to one dentist. They share.",
            "mild_failure": "You nod off mid-shift and snore across the whole fleet.",
            "failure": "You send car forty-one into a river.",
            "critical_failure": "You declare a taxi emergency. The army asks questions.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Offer him a cup of tea",
            "description": "He's come a long way.",
            "critical_success": "Over three cups he becomes a real friend of the household. He says he'll always come if you call, and you needn't use a phone.",
            "success": "A nice long natter in the kitchen about one-way systems.",
            "mild_success": "He has one cup and a great many biscuits.",
            "mild_failure": "He leaves the meter running outside. He mentions it at the end.",
            "failure": "The whole fleet turns up for tea.",
            "critical_failure": "He takes off his shoes and doesn't leave until Thursday.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Say you didn't order anything",
            "description": "Which is true.",
            "critical_success": "'Very wise,' says the driver, and hands you a free air freshener shaped like a tree. It smells magnificent.",
            "success": "He shrugs, toots and goes. Your ear is quiet for the first time in days.",
            "mild_success": "He goes, but your hearing aid sulks.",
            "mild_failure": "He tells dispatch, at volume, inside your head.",
            "failure": "Dispatch bans you from all cabs north of the kettle.",
            "critical_failure": "All forty cars ahead of him arrive to check.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
