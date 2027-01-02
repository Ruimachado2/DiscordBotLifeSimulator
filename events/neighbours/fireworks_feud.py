# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_fireworks_feud [neighbours/after_neighbour_fireworks_feud.py]: join_the_party on a win (in 2 to 8 days)
#   after_neighbour_fireworks_feud_badly [neighbours/after_neighbour_fireworks_feud_badly.py]: join_the_party on a loss (in 2 to 8 days)
# --- End of story links ---

# The Fireworks Feud

EVENT = {
    "id": "neighbour_fireworks_feud",
    "title": "The Fireworks Feud",
    "description": (
        "The neighbours are celebrating their tortoise's 60th birthday with fireworks. Every rocket is pointed at your house. They say this is just chance.\n\nA spinning firework has just come off its post and is rolling up your path."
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
            "failure_effects": {"health": -30},
            "deadly": "Lit the old rocket from the loft at a tortoise's birthday",
            "money_lost": {"mild_failure": "-M"},
        },
        {
            "label": "Join the party",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "disaster_snail_treaty"}]},
                    "success": "You and the tortoise both respect slow kings and queens. The party is lovely and no more rockets come your way.",
                    "failure": "You mention you know a snail king. The tortoise takes it badly and the whole party sees.",
                }
            ],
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
            "label": "Hose down the spinning firework",
            "key": "hose_down_the_catherine_wheel",
            "description": "Put it out before it reaches the bins.",
            "critical_success": "One perfect spray and the spinning firework goes out. The firefighters at the end of the road give you a little cheer.",
            "success": "You put out the wheel and save the bins. You feel very brave and slightly damp.",
            "mild_success": "You put it out, but also soak the neighbours. They take it as a challenge.",
            "mild_failure": "The hose gets bent and stops at the worst moment. The wheel spins happily among the bins.",
            "failure": "The spinning firework flies off and burns your eyebrows a bit on its way to the shed.",
            "critical_failure": "You hose the neighbours' fuse box instead. The whole street goes dark, and they blame you.",
            "checks": {"fitness": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Be in charge of the launch",
            "key": "run_their_mission_control",
            "description": "You have the clipboard for it.",
            "conditions": {
                "happened": [
                    {
                        "event": "neighbour_garden_rocket",
                        "option": "run_mission_control",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "You count every rocket up and away from your house, in order. The tortoise's family hire you for his hundredth.",
            "success": "A flawless display, all pointed at the sky. Dolores watches and gives you a nod.",
            "mild_success": "Most go up. One goes the long way, past your shed.",
            "mild_failure": "You say 'we have liftoff' and they light them all at once.",
            "failure": "You've got the list upside down. So are some of the rockets.",
            "critical_failure": "The finale goes off indoors. Theirs, happily, and then yours.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": 20},
        },
        {
            "label": "Blow the Chief's whistle",
            "description": "Three blasts. Everyone stops.",
            "critical_success": "They stop, turn the whole lot round and finish by spelling CHIEF over the sea.",
            "success": "Three blasts and silence. Even the spinning firework lies down.",
            "mild_success": "The display stops and is turned politely away from your house.",
            "mild_failure": "They stop, all but one rocket, which does what it likes.",
            "failure": "They can't hear it over the rockets.",
            "critical_failure": "The whistle's full of fluff and makes no noise. The spinning firework carries on, faster.",
            "key": "member_call_ceasefire",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
                "health": "-XS",
            },
            "difficulty": "easy",
        },
    ],
}
