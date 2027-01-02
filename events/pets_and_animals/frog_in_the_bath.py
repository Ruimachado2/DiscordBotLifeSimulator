# Something in the Teapot

EVENT = {
    "id": "pet_newt_in_teapot",
    "title": "Something in the Teapot",
    "description": "You lift the lid of the teapot and a newt looks up at you from the bottom. It has clearly been there a while and has made it nice.",
    "options": [
        {
            "label": "Carry it to the pond",
            "description": "Teapot and all.",
            "critical_success": "At the pond an old frog thanks you very politely and gives you a coin from the bottom of the water.",
            "success": "The newt slips home and the frogs see you do it.",
            "mild_success": "The newt goes, though not before a long look.",
            "mild_failure": "You slop most of the water on your shoes.",
            "failure": "You trip and the newt finishes up down your neck.",
            "critical_failure": "It's the wrong pond. The frogs hold a meeting about you.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "standing": {
                "success": {
                    "frogs": "+1",
                },
                "critical_success": {
                    "frogs": "+2",
                },
                "critical_failure": {
                    "frogs": "-2",
                },
            },
            "conduct": "kind",
        },
        {
            "label": "Let it stay",
            "description": "Buy another teapot.",
            "critical_success": "It's a lucky newt. You find money in two coat pockets that week.",
            "success": "A quiet, easy house guest.",
            "mild_success": "It stays, but sulks at visitors.",
            "mild_failure": "You forget, and nearly pour the kettle in.",
            "failure": "It invites friends and you're out of crockery.",
            "critical_failure": "A guest pours from the wrong pot and tells everyone.",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Study it carefully",
            "description": "With a notebook.",
            "critical_success": "Your notes on newt habits are printed in a real science magazine, with a small fee.",
            "success": "You learn all sorts of damp facts.",
            "mild_success": "You learn it likes the dark.",
            "mild_failure": "It won't do anything while you're looking.",
            "failure": "You get so close that it spits at your eye.",
            "critical_failure": "You fill a notebook and then drop it in the teapot.",
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
        },
        {
            "label": "Put the lid back",
            "description": "Have coffee.",
            "critical_success": "When you next look it has tidied up and left a shiny button, which turns out to be valuable.",
            "success": "Coffee is very nice, actually.",
            "mild_success": "You think about the newt all morning.",
            "mild_failure": "You can't stop checking.",
            "failure": "The coffee pot has one in too.",
            "critical_failure": "The newt knocks from inside all night.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
        {
            "label": "Ask it, in frog language, what it wants",
            "key": "member_speak_pond",
            "description": "Newts usually speak a bit of Frog.",
            "conditions": {"flags": ["member_frogs"]},
            "critical_success": "The pond sent it with their best wishes and a coin from the bottom of the water, and it was too shy to say.",
            "success": "It wanted a lift home and was waiting for an official. You're one.",
            "mild_success": "It wants a biscuit first, and then it'll go.",
            "mild_failure": "Its accent is so thick that you agree to something about Tuesdays.",
            "failure": "It wants to live with you for safety, and now there are forms.",
            "critical_failure": "You call it a tadpole. It isn't one, and it isn't leaving until you've apologised properly.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
