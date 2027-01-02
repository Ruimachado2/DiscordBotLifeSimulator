# How the character meets the cult. Its outcome counts for the cult.

EVENT = {
    "id": "faction_cult_leaflet",
    "title": "The Lesser Llama Wants You",
    "description": (
        "A smiling man in a beige robe is handing a leaflet to everyone who passes, members included. It shows a small, "
        "unimpressive llama surrounded by golden light. 'The Lesser Llama sees "
        "you,' he says. 'It is not very impressed either. Come to our potluck.'\n\n"
        "There's a flapjack stapled to the leaflet."
    ),
    "faction": "cult",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Go to the potluck",
            "description": "Free food. They'll expect to see you again.",
            "critical_success": "The potluck is wonderful. Everyone is lovely, the llama-shaped quiche is amazing, and they make you an honorary Lesser Acolyte on the spot.",
            "success": "You eat well, chant a little, and leave with a beige robe and a lot of new friends. They hope you'll come back.",
            "mild_success": "The food is fine and the chanting is short. You leave with a flapjack and a vague feeling of belonging.",
            "mild_failure": "You eat someone's sacred hummus by mistake. They forgive you, but they don't forget.",
            "failure": "You laugh during the Silent Llama Minute. Everyone turns round. Slowly.",
            "critical_failure": "You knock over the llama statue. Its head comes off. The room goes very quiet, and you are asked to leave by the back door.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["llama_follower"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["llama_follower"]},
                    "critical_success": "The potluck is wonderful. Everyone is lovely, the llama-shaped quiche is yours this time, and it's gone in four minutes. There are requests for the recipe.",
                    "success": "You eat well, chant from memory and save seats for the newcomers. They leave with beige robes. You leave with the leftovers.",
                    "mild_success": "The food is fine and the chanting is short. You spend most of it showing people where the cushions are.",
                },
            ],
        },
        {
            "label": "Ask a lot of questions",
            "description": "Why the LESSER llama?",
            "critical_success": "Your questions are so good they make you head of the Theology Committee. The answer, it turns out, is 'humility'. You like that.",
            "success": "The man is delighted anybody asked. He talks for an hour. You come away knowing far too much about llamas and liking these people.",
            "mild_success": "You learn that the Greater Llama exists, but they don't talk about it. Intriguing.",
            "mild_failure": "Your questions make the man nervous. He gives you a second flapjack to stop you asking more.",
            "failure": "You ask about the Greater Llama. Everyone gasps. The man takes the flapjack back.",
            "critical_failure": "You accidentally prove the Lesser Llama doesn't exist. The man cries. You're on their list now.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["llama_follower"]},
                    "success": "The man is delighted anybody asked. He talks for an hour, gets two things wrong, and you put him right as humbly as you can.",
                },
            ],
        },
        {
            "label": "Eat the flapjack and walk off",
            "description": "No commitment. Just a snack.",
            "critical_success": "It's the best flapjack you've ever had. You feel at peace with the world, and with llamas, for some reason.",
            "success": "A good flapjack. You walk away happy. Somewhere, a small llama approves of you, a little.",
            "mild_success": "It's an okay flapjack. You throw the leaflet away but keep thinking about the llama.",
            "mild_failure": "The flapjack is very dry. You walk off coughing while the man waves.",
            "failure": "The flapjack contains raisins that look like little eyes. You can't stop thinking about them.",
            "critical_failure": "You choke on the flapjack. The man saves you with the Llama Manoeuvre and now you owe the cult your life.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"cult": "-1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "wanted_sacred_llama", "option": "give_him_a_nice_scratch"}
                        ]
                    },
                    "success": "A good flapjack. The man watches you closely. 'Bartholomew speaks of you,' he says, and you leave a bit quickly.",
                    "failure": "'Are you the llama person?' he shouts after you. The raisins watch too.",
                },
            ],
        },
        {
            "label": "Report them to the council",
            "description": "This seems like a council thing.",
            "critical_success": "The council is thrilled. It turns out the cult owes thirty years of parking fines. You get a thank-you card from the council, and a curse from the cult.",
            "success": "The council takes notes and promises to 'look into llama activity'. The cult hears about it, of course.",
            "mild_success": "The council sends a form. The cult finds out and leaves a note that is polite but very unfriendly.",
            "mild_failure": "The council asks you to fill in the form in triplicate. The cult sends you a flyer anyway.",
            "failure": "The council official in charge of cults is a member of the cult.",
            "critical_failure": "The council fines YOU for not having a permit to report a cult. The cult laughs.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"rep": {"council": "+1", "cult": "-2"}},
            "failure_sets": {"rep": {"cult": "-1"}},
        },
        {
            "label": "Mention you're a High Acolyte",
            "description": "Modestly, of course.",
            "critical_success": "He drops every leaflet, bows low and gives you the whole tray of flapjacks. The Lesser Llama's favour is yours.",
            "success": "He blushes, asks for your blessing and gives you an extra flapjack.",
            "mild_success": "He believes you, eventually, after you describe the robes.",
            "mild_failure": "He asks for the secret handshake. You invent one. He looks doubtful.",
            "failure": "'A High Acolyte would never boast,' he says, very sadly.",
            "critical_failure": "He fetches the others to meet you. You are there until dark, blessing leaflets.",
            "conditions": {
                "happened": [
                    {"event": "faction_cult_ritual", "option": "volunteer", "outcome": "big_win"}
                ],
                "not_happened": [
                    {
                        "event": "faction_high_acolyte",
                        "option": "hand_back_the_hood",
                        "outcome": "win",
                    }
                ],
            },
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"cult": "+1"}},
        },
        {
            "label": "Show him your blank card",
            "key": "member_show_blank_card",
            "description": "He's new. Be gentle.",
            "conditions": {"flags": ["member_cult"]},
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success": "He's never met a real member. He asks you to sign the blank card, then remembers, is very embarrassed, and gives you all the flapjacks.",
            "success": "He sees the card, lowers his voice and gives you the good flapjack, the one without a staple.",
            "mild_success": "He takes a while to work out what he's looking at, then nods.",
            "mild_failure": "He thinks it's a leaflet that's gone wrong and gives you a new one.",
            "failure": "He asks what's on it. You explain for some time.",
            "critical_failure": "He drops all his leaflets and the wind has them. You're both there till dark.",
        },
    ],
}
