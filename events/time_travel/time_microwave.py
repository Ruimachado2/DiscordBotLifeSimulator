# The Time Machine Microwave
# The start of the time travel story. Rare, and happens only once.

EVENT = {
    "id": "time_microwave",
    "sets": {"flags": ["time_traveller"]},
    "weight": 0.4,
    "once": True,
    "title": "The Time Machine Microwave",
    "description": (
        "You put a leftover curry in your second-hand microwave and press "
        "the button marked \"DO NOT PRESS\" by mistake. There is a flash, a "
        "ding, and suddenly it is last Wednesday.\n\n"
        "You can see past-you through the window, eating the same curry. "
        "The microwave is still humming. It seems to want another go."
    ),
    "options": [
        {
            "label": "Go back and fix a mistake",
            "description": "Undo that embarrassing thing you said.",
            "success": "You sneak back and stop yourself from waving at someone who was waving at the person behind you. History is improved. Your dignity is restored.",
            "failure": "You try to stop yourself waving, but you trip, and past-you sees future-you and screams. Now there are two of you in the memory, both waving at the wrong person.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"}
        },
        {
            "label": "Check tomorrow's lottery numbers",
            "description": "Set the dial forward instead.",
            "success": "You jump ahead a day, memorise the numbers, come back and win a modest jackpot. You use some of the money to buy a much nicer curry.",
            "failure": "You jump ahead, memorise the numbers, then get back and realise the microwave also reheated your brain. You can only remember the number 7. You buy forty tickets with 7 on them.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": "+M", "happiness": "+S"}
        },
        {
            "label": "Have a chat with past-you",
            "description": "Give yourself some advice.",
            "success": "You knock on your own door and give past-you some excellent advice. Past-you is surprisingly calm about it and even offers you some curry.",
            "failure": "Past-you thinks you're an intruder and chases you out with a spatula. You now have a bruise you remember both giving and receiving.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "intelligence": "+M", "happiness": "+S"}
        },
        {
            "label": "Unplug it immediately",
            "description": "Some doors should stay shut.",
            "success": "You unplug it and pop back to the present with a small fizz. Your curry is perfectly reheated. You decide never to mention this to anyone.",
            "failure": "You pull the plug and the microwave keeps humming anyway. It's not plugged in. It was never plugged in. It flashes \"SEE YOU SOON\" on its little clock.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+XS"}
        }
    ]
}
