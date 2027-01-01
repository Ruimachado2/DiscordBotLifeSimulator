# The Key Card

EVENT = {
    "id": "travel_hotel_key_card",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Key Card Won't Work",
    "description": (
        "It is late. You have tapped the key card on the door of room 214 eleven times. The little light stays red, like a very small and sarcastic traffic signal.\n\n"
        "A voice inside the room says, 'Yes?' It is not a voice you were expecting."
    ),
    "options": [
        {
            "label": "Apologise and walk away",
            "description": "Politely, with a hurry.",
            "critical_success": "You discover your room is 241, two doors down, and has a free bottle of fizz. The wrong room's guest sends a card.",
            "success": "You head back to reception, apologising to the corridor as you go, and get a new card.",
            "mild_success": "You find the right room after wandering past six more doors. Good enough.",
            "mild_failure": "You apologise so much that the voice in room 214 invites you in for a cup of tea. You decline, after a pause.",
            "failure": "You lose your way and spend twenty minutes finding the lift, which is the stairs.",
            "critical_failure": "You walk the wrong way into a linen cupboard and the door locks behind you. You are found at breakfast.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+XS"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Go to reception",
            "description": "The night porter is a professional.",
            "critical_success": "The night porter gives you an upgrade to the honeymoon suite, with a spa bath and a basket of tiny soaps.",
            "success": "The night porter sorts you out in a minute with a new key and a sympathetic nod.",
            "mild_success": "The porter has to wake the manager. You get a new key and a very pointed stare.",
            "mild_failure": "The porter is asleep. You ring the bell eleven times and he wakes as if from a long winter.",
            "failure": "Reception says you have been booked for a different night. A different month, in fact.",
            "critical_failure": "The porter says you are not in the system and you are escorted by a very small dog to the car park.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+XS", "money": "-XS"},
        },
        {
            "label": "Try the door with a credit card",
            "description": "It works in films.",
            "critical_success": "The door opens with a click and a cinematic sound. Inside, the room is yours, and so is the mini bar.",
            "success": "After a minute of jiggling, the door gives in. You step into the room and give the corridor a small bow.",
            "mild_success": "The door opens a crack, which is enough for you to get your suitcase through.",
            "mild_failure": "The credit card gets stuck in the door and you have to leave it there for the night.",
            "failure": "A passing guest asks if you are a burglar, and then asks if you can do theirs as well.",
            "critical_failure": "The alarm goes off, the lights flash and security arrives with a very long torch.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Talk to the voice",
            "description": "It might be helpful.",
            "critical_success": "The voice belongs to a retired magician, who lets you in, makes you a toastie and does one card trick. A lovely evening.",
            "success": "The voice says 'try the other end of the corridor', and it was right.",
            "mild_success": "The voice says 'I'm not wearing anything' and you step back quickly. It then gives you directions.",
            "mild_failure": "The voice answers every question with 'Yes?' and you give up.",
            "failure": "The voice says 'who told you my room number?' and the conversation does not recover.",
            "critical_failure": "The voice calls security, then calls the local radio, and then calls its mother.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
    ],
}
