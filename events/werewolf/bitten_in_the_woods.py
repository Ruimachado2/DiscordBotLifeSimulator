# Something in the Woods

EVENT = {
    "id": "wolf_bitten",
    "conditions": {"form": "human"},
    "weight": 0.12,
    "once": True,
    "title": "Something in the Woods",
    "description": (
        "You're camping. It's a full moon. Something very large and very "
        "hairy is rummaging through your cool box, eating your sausages.\n\n"
        "It looks up at you. Its eyes glow. It has mustard on its chin."
    ),
    "options": [
        {
            "label": "Offer it the rest of the sausages",
            "description": "Peace through processed meat.",
            "critical_success": "It eats the sausages, licks your hand without any teeth and leaves a neatly wrapped pine cone as a thank-you. You stay entirely, happily human.",
            "success": "It takes the sausages, nods politely and lopes off into the night. You keep your sleeping bag and your humanity.",
            "mild_success": "It takes the sausages and leaves you unbitten, but it also takes your sleeping bag. It's a long, cold, human night.",
            "mild_failure": "It takes the sausages and gives you the tiniest nip on the thumb, barely a scratch. By the next full moon you're a werewolf anyway, just a smaller one.",
            "failure": "It takes the sausages and, as a thank-you, gives you a friendly little nip. You feel strangely hairy by morning.",
            "critical_failure": "It wants more sausages. You have none. It bites you out of sheer disappointment. You're a werewolf now, and you smell faintly of mustard forever.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_sets": {"form": "werewolf"}
        },
        {
            "label": "Fight it off",
            "description": "With a tent pole.",
            "critical_success": "You swing the tent pole like a legendary knight. The creature flees, dropping a tooth as a souvenir, and the campsite names a shower block after you.",
            "success": "You poke it on the nose. It yelps, looks deeply offended and leaves. You are the bravest camper alive.",
            "mild_success": "You win, but your tent is shredded and you spend the night in the car. Still: no bite, no fur, no full moons.",
            "mild_failure": "You land one good blow before it nips your ankle, whimpers an apology and limps off. You're a werewolf now, with a bruise.",
            "failure": "The tent pole snaps. The creature bites you, apologises (somehow) and runs away. Your eyebrows are growing fast.",
            "critical_failure": "You trip over a guy rope and hit yourself with the tent pole. It bites you, mainly out of pity. You wake up hairy, sore and humiliated.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": "-M"},
            "failure_sets": {"form": "werewolf"}
        },
        {
            "label": "Ask to join the pack",
            "description": "It looks like it's having a great time.",
            "critical_success": "It bites you, howls a welcome, and the whole pack turns up to throw you a party. You're a werewolf with fifteen new best friends.",
            "success": "It considers you, then gently bites your arm. You wake up at sunrise, naked in a field, feeling incredible. You're a werewolf now.",
            "mild_success": "It bites you, but reluctantly. You're a werewolf now, and the pack lets you in on probation, which mostly means fetching sticks.",
            "mild_failure": "It sniffs you thoroughly, then wanders off. You stay human, with the distinct feeling you've been politely turned down.",
            "failure": "It laughs at you. A werewolf laughing is a terrible sound. You go home, unbitten and a little hurt.",
            "critical_failure": "It laughs so hard it falls over, then howls for the rest of the pack to come and laugh too. They do, all night. You stay human and mortified.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"form": "werewolf"}
        },
        {
            "label": "Zip up the tent and hide",
            "description": "It can't get you if you can't see it.",
            "critical_success": "You hear munching and footsteps fading away. In the morning your cool box has been washed up and restocked with better sausages.",
            "success": "You hear munching, a burp and footsteps fading away. In the morning, your cool box has been neatly washed up.",
            "mild_success": "It leaves, but not before using your tent as a scratching post. You're unbitten, unhurt and the owner of a tent with no walls.",
            "mild_failure": "It sniffs around the tent all night, breathing heavily on the zip. It never comes in. You never sleep.",
            "failure": "It decides your tent looks cosy and climbs in. You spend the night spooning a werewolf. It doesn't bite. Probably.",
            "critical_failure": "It climbs in, snores, hogs the sleeping bag and steals your pillow. At dawn it licks your face goodbye. It doesn't bite, but you'll never camp again.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"}
        }
    ]
}
