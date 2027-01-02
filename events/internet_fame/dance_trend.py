# The Dance That Spread Too Far

EVENT = {
    "id": "net_dance_trend",
    "stages": ["teen", "young_adult"],
    "title": "The Dance That Spread Too Far",
    "description": (
        "You made up a silly dance in the kitchen: three wiggles, a hop, "
        "and a move where you pretend to be a confused lobster. You posted it. "
        "Now everyone's doing it: footballers, newsreaders, a bishop.\n\n"
        "Nobody knows it was you. Yet. A lobster restaurant wants the dancer for an advert."
    ),
    "options": [
        {
            "label": "Reveal yourself as the creator",
            "description": "Take the credit. And your lobster.",
            "critical_success": "You prove it with the original video. The bishop does the dance in your honour. The lobster advert pays a fortune.",
            "success": "You're credited as the inventor. The lobster restaurant signs you up and the cheque clears, and for a while you're the talk of the town.",
            "mild_success": "Most people believe you. A few claim their cousin made it up. You still get a free lobster.",
            "mild_failure": "Six other people also claim to have invented it. One of them is very convincing and has a better lobster.",
            "failure": "Nobody believes you. A footballer is officially credited and does a lap of honour.",
            "critical_failure": "You're accused of stealing your own dance. The internet decides you are guilty.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["mood_viral"]},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_viral_sneeze"}]},
                    "success": "'First the sneeze, now the lobster,' says the newsreader. You've done it twice now, and the restaurant signs at once.",
                    "failure": "Nobody believes the Sneeze Person can also dance. A footballer does the lap of honour.",
                },
            ],
        },
        {
            "label": "Do the dance on the roof of the local school",
            "key": "do_the_dance_on_the_roof_of_the_school",
            "description": "The most extreme version. For the views.",
            "critical_success": "You do the lobster perfectly on the roof at sunset. It's the most-watched dance video of the year. You're a legend.",
            "success": "The rooftop version goes massive. You climb down to cheers and a telling-off you'll treasure.",
            "mild_success": "You do it, but the wind takes your hat. Still a lot of views.",
            "mild_failure": "You do the hop and land in the gutter. The video is just your legs, kicking.",
            "failure": "The lobster move takes you off the edge and into the bins. The caretaker arrives slowly.",
            "critical_failure": "You hop straight through a skylight into the middle of a maths exam. Everyone gets a zero. Your name is in the newsletter.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Danced like a dizzy lobster on a school roof and fell",
            "sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Invent a new, even sillier dance",
            "description": "Do it while people still love lobsters.",
            "critical_success": "Your second dance, the 'baffled crab', is even bigger. You get a TV slot to teach it. The nation crabs together.",
            "success": "The new dance catches on. Two hits in a row. The internet's dancing genius.",
            "mild_success": "Mild success. Some people do it, mostly your aunties.",
            "mild_failure": "The new dance flops. People say it's 'too much like the lobster one'.",
            "failure": "You pull a hamstring inventing a move called the 'angry prawn'.",
            "critical_failure": "The new dance is so embarrassing it makes the old one unfashionable too. You're blamed for killing both.",
            "checks": {"happiness": 1, "fitness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Stay anonymous",
            "description": "Watch the bishop dance and smile secretly.",
            "critical_success": "Every time you see someone do your dance, a warm secret glow fills you. It's better than fame. Probably.",
            "success": "You enjoy it privately. Nobody knows. It's your little joke on the world.",
            "mild_success": "You stay anonymous, though it's hard not to say 'that's mine' at weddings.",
            "mild_failure": "Your mum tells everyone at the shop it was you. Nobody believes her either.",
            "failure": "You do the dance badly at a party and someone says 'you're doing it wrong'. To you. The inventor.",
            "critical_failure": "The footballer who's credited with your dance moves in next door. He does it every morning in his garden.",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
    ],
}
