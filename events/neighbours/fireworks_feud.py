# The Fireworks Feud

EVENT = {
    "id": "neighbour_fireworks_feud",
    "title": "The Fireworks Feud",
    "description": (
        "The neighbours are celebrating their tortoise's 60th birthday "
        "with a fireworks display. Every rocket is pointed at your house. "
        "They insist this is 'a coincidence of angles'.\n\n"
        "A Catherine wheel has just spun off its post and is rolling up "
        "your path, looking for something to do."
    ),
    "options": [
        {
            "label": "Light your own display back",
            "description": "There's a box of rockets in the loft. Very old. Very big.",
            "critical_success": "Your display is breathtaking. The neighbours stop, stare and applaud. The tortoise is thought to have smiled.",
            "success": "Your fireworks light up the sky and spell out 'HAPPY BIRTHDAY TORTOISE'. Everyone cheers, even the neighbours.",
            "mild_success": "Half your rockets fizzle out, but the other half are lovely. A decent effort.",
            "mild_failure": "Your biggest rocket goes sideways into the neighbours' shed. Nobody's hurt, but the shed is gone.",
            "failure": "The old rockets go off all at once, mostly towards you.",
            "critical_failure": "You light the biggest rocket from the loft, it doesn't go anywhere, and neither do you, ever again.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Lit the old rocket from the loft at a tortoise's birthday",
            "money_lost": {"mild_failure": "-M"},
        },
        {
            "label": "Join the party",
            "description": "Bring a card for the tortoise.",
            "critical_success": "You and the neighbours become firm friends. The tortoise sits on your lap all evening. You're invited to its 61st.",
            "success": "The party is lovely, the cake is shaped like a tortoise and nobody points rockets at you any more.",
            "mild_success": "A nice evening, though you sit next to a man who talks only about sprouts.",
            "mild_failure": "Your card says 'Happy 50th'. The tortoise is offended. It turns its back on you.",
            "failure": "You trip over the tortoise. It's fine, but the whole party sees, and now you're 'the tortoise kicker'.",
            "critical_failure": "You accidentally sit on the cake. Then the tortoise. The tortoise is fine. The cake isn't. Neither is your name on the street.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Hide under the stairs",
            "description": "Until it's over. Or the tortoise is 61.",
            "critical_success": "You nap under the stairs and wake up at dawn, calm and rested. You missed it all, and that was the point.",
            "success": "You wait it out under the stairs with a torch and a book. Peaceful, if a bit dusty.",
            "mild_success": "You hide until it stops. It goes on for four hours, but you get through a whole box of biscuits.",
            "mild_failure": "The Catherine wheel follows you inside. It's under the stairs too.",
            "failure": "A rocket comes through the letterbox. You leave the stairs at speed.",
            "critical_failure": "You get stuck under the stairs and have to be rescued by the neighbours. They film it for the tortoise.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Hose down the Catherine wheel",
            "description": "Put it out before it finds the car.",
            "critical_success": "One perfect blast and the Catherine wheel fizzles out. The firemen at the end of the road give you a little cheer.",
            "success": "You put out the wheel and save the car. You feel very brave and slightly damp.",
            "mild_success": "You put it out, but also soak the neighbours. They take it as a challenge.",
            "mild_failure": "The hose kinks at the worst moment. The wheel spins happily under the car.",
            "failure": "The Catherine wheel spins off and singes your eyebrows on its way to the shed.",
            "critical_failure": "You hose the neighbours' fuse box instead. The whole street goes dark, and they blame you.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M"},
        },
    ],
}
