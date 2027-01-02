# The creepy man in the bunny suit: met only on a gloomy day. Real or
# imagined? No card ever says.

EVENT = {
    "id": "cast_bunny_arrives",
    "title": "The Man in the Bunny Suit",
    "description": (
        "It's been a grey sort of week. Tonight, taking the bins out, you notice a man "
        "standing under the streetlight in a full pink bunny suit. The ears are a bit "
        "bent. The smile on the head is painted on, and it's too wide.\n\n"
        "He waves, slowly. 'I'm {bunny},' he says, though his mouth doesn't move. "
        "'I've heard all about you.' The cat next door walks straight past him without looking."
    ),
    "conditions": {"cast": {"bunny": "unmet"}, "gloom": {"min": 1}},
    "stages": ["young_adult", "adult", "senior"],
    "weight": 24,
    "options": [
        {
            "label": "Wave back",
            "description": "Be polite. He's probably just going to a party.",
            "critical_success": "You wave back and {bunny} does a cheerful little hop, then vanishes behind a hedge. You feel oddly lighter. Maybe he's harmless. Maybe.",
            "success": "{bunny} nods, as if you'd passed a test, and shuffles off into the dark. You almost laugh about it in the morning.",
            "mild_success": "{bunny} waves for a little too long. You go inside. When you check the window, he's still waving.",
            "mild_failure": "{bunny} tilts his big head. 'Lovely bins,' he says. 'Shame about everything else.' He's gone before you can answer.",
            "failure": "{bunny} waves back and starts listing, in a soft voice, every embarrassing thing you've ever done. He knows about the school play.",
            "critical_failure": "{bunny} follows you to the door and says goodnight through the letterbox. Every night this week. Nobody else ever seems to hear him.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"bunny": "+1"}},
            "failure_sets": {"cast": {"bunny": "-1"}, "gloom": "+1"},
        },
        {
            "label": "Ask what he wants",
            "description": "Straight to the point.",
            "critical_success": "'Just to say hello,' says {bunny}, and hands you a carrot. It's a perfectly normal carrot. You eat it. It's a good carrot.",
            "success": "'Company,' says {bunny}. He sits on your wall, says nothing for ten minutes, then leaves. It's strangely nice.",
            "mild_success": "'Oh, you'll see,' says {bunny}. It's not a comforting answer, but at least he says it kindly.",
            "mild_failure": "'To watch,' says {bunny}. He doesn't say what. You lock the door twice.",
            "failure": "'To remind you,' says {bunny}, 'that nobody else would come out here to talk to you.' Then he hops away, giggling.",
            "critical_failure": "{bunny} leans in close. Inside the eye holes there's just more dark. 'I want to stay,' he whispers. You don't sleep.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"bunny": "+1"}},
            "failure_sets": {"cast": {"bunny": "-2"}, "gloom": "+1"},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Run back inside",
            "description": "Bins can wait. Everything can wait.",
            "critical_success": "You make it inside in record time and laugh at yourself. When you look again there's nobody there, just a lamppost and a soggy leaf.",
            "success": "You bolt the door. Through the glass, {bunny} gives you a thumbs up, as if you'd done well. Then he's gone.",
            "mild_success": "You get inside, heart pounding. In the morning there's a single pink tuft of fur on the step. Or is it fluff off your dressing gown?",
            "mild_failure": "You run, drop the bin bag and leave it. In the morning it's been tidied, tied in a neat bow, with a paw print on it.",
            "failure": "You run inside, but {bunny} is somehow already on your sofa. 'Took your time,' he says. You blink, and he's gone.",
            "critical_failure": "You trip on the step and lie there while {bunny} stands over you, sighing. 'This is why,' he says. 'This is exactly why.'",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "sets": {"cast": {"bunny": "+0"}},
            "failure_sets": {"cast": {"bunny": "-1"}, "gloom": "+1"},
        },
        {
            "label": "Point him out to a stranger",
            "key": "point_him_out_to_a_passer_by",
            "description": "Someone else must be seeing this.",
            "critical_success": "The stranger sees him too! 'Nice suit, mate,' they say. {bunny} looks offended and stomps off. You are not mad. Probably.",
            "success": "The stranger squints and says 'the big rabbit? Yeah, he's always about.' That's... good? You think it's good.",
            "mild_success": "The stranger shrugs and says they 'think they see something'. {bunny} waves at them. They don't wave back.",
            "mild_failure": "The stranger looks right at {bunny} and says 'what man?' {bunny} puts a paw to his painted lips. Shh.",
            "failure": "The stranger sees nothing, and gives you a worried look and a leaflet about talking to someone. {bunny} reads it over your shoulder.",
            "critical_failure": "You point. The stranger sees nothing. You point harder. {bunny} points at you too. The stranger crosses the road, quickly.",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "The stranger is no help, so you ring {friend}, who says 'big rabbit? Describe him.' Being asked is strangely calming.",
                    "failure": "The stranger sees nothing. You ring {friend}, and by the time they pick up, there's nothing under the streetlight at all.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"bunny": "+0"}},
            "failure_sets": {"cast": {"bunny": "-1"}, "gloom": "+1"},
        },
    ],
}
