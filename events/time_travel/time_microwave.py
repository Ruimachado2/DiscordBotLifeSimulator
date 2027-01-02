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
        'the button marked "DO NOT PRESS" by mistake. There is a flash, a '
        "ding, and suddenly it is last Wednesday.\n\n"
        "You can see past-you through the window, eating the same curry. "
        "The microwave is still humming. It seems to want another go."
    ),
    "options": [
        {
            "label": "Go back and fix a mistake",
            "description": "Undo that embarrassing thing you said.",
            "critical_success": "You fix the wave, then three other embarrassing moments while you're there. Past-you has never been so smooth. You feel lighter than air.",
            "success": "You sneak back and stop yourself from waving at someone who was waving at the person behind you. History is improved. Your dignity is restored.",
            "mild_success": "You stop the wave, but past-you sneezes loudly instead, in the same spot. It's a slightly less embarrassing memory.",
            "mild_failure": "You turn the wave into a thumbs up. It's just as bad. Now you remember both versions and wince twice.",
            "failure": "You try to stop yourself waving, but you trip, and past-you sees future-you and screams. Now there are two of you in the memory, both waving at the wrong person.",
            "critical_failure": "You trip into past-you, who drops the curry on the person you were waving at. The memory is now a wave, a scream and a stain.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
        },
        {
            "label": "Check tomorrow's lottery numbers",
            "description": "Set the dial forward instead.",
            "critical_success": "You win the jackpot and the bonus ball. You buy the nicest curry money can buy, and a microwave-safe bowl to honour the occasion.",
            "success": "You jump ahead a day, memorise the numbers, come back and win a modest jackpot. You use some of the money to buy a much nicer curry.",
            "mild_success": "You remember four of the numbers and win enough for a curry and a pint. Time travel doesn't pay as well as you'd think.",
            "mild_failure": "You remember every number but buy the ticket a minute too late. The shop sells you a scratchcard instead. It wins nothing.",
            "failure": "You jump ahead, memorise the numbers, then get back and realise the microwave also reheated your brain. You can only remember the number 7. You buy forty tickets with 7 on them.",
            "critical_failure": "You turn the dial the wrong way and arrive just in front of a mammoth. It has never seen a lottery slip and isn't interested.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "deadly": "Trampled by a mammoth after a misread microwave dial",
        },
        {
            "label": "Have a chat with past-you",
            "description": "Give yourself some advice.",
            "critical_success": "Your advice is so good that present-you suddenly remembers taking it. You share the curry and agree you're both doing brilliantly.",
            "success": "You knock on your own door and give past-you some excellent advice. Past-you is surprisingly calm about it and even offers you some curry.",
            "mild_success": "Past-you listens to half the advice. You now remember sort of following it, which is better than nothing.",
            "mild_failure": "Past-you is suspicious, takes your advice to 'stop eating that curry' and won't share. You go home hungry and confused.",
            "failure": "Past-you thinks you're an intruder and chases you out with a spatula. You now have a bruise you remember both giving and receiving.",
            "critical_failure": "You're arrested for breaking into your own home. Past-you gives a statement to the police. It is not flattering.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "intelligence": "+M", "happiness": "+S"},
        },
        {
            "label": "Unplug it immediately",
            "description": "Some doors should stay shut.",
            "critical_success": "You unplug it and land back in the present with a perfect curry, a good night's sleep and the feeling you've dodged something huge.",
            "success": "You unplug it and pop back to the present with a small fizz. Your curry is perfectly reheated. You decide never to mention this to anyone.",
            "mild_success": "You unplug it and pop back to the present, but the curry is still frozen in the middle. Some things time can't fix.",
            "mild_failure": "You unplug it, but it goes on dinging at random for an hour. You jump at every ding for a week.",
            "failure": 'You pull the plug and the microwave keeps humming anyway. It\'s not plugged in. It was never plugged in. It flashes "SEE YOU SOON" on its little clock.',
            "critical_failure": "You unplug it and arrive back in the present a day late. Your curry has gone off. The microwave clock reads 'MISS ME?'.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "health": "+XS"},
        },
    ],
}
