# The School Trip Coach

EVENT = {
    "id": "travel_school_coach",
    "title": "The School Trip Detour",
    "description": (
        "The school trip to the science museum is going wrong. The coach "
        "driver, Clive, has taken a 'short cut' and you're now somewhere "
        "in the hills, on a road that keeps getting narrower. Clive says "
        "he's 'following his heart'.\n\n"
        "The teacher is asleep. A sheep is staring through the window."
    ),
    "stages": ["teen"],
    "options": [
        {
            "label": "Take charge of the map",
            "description": "Someone has to.",
            "critical_success": "You navigate the coach back to the motorway and arrive at the museum early. The class carries you in on their shoulders.",
            "success": "You find the right road and get everyone to the museum only an hour late. Clive is quietly grateful.",
            "mild_success": "You get back on track eventually, via a garden centre. Everyone buys a cactus.",
            "mild_failure": "The map is upside down. You end up in Wales.",
            "failure": "You lead the coach into a farmyard. It takes three tractors to get it out.",
            "critical_failure": "You direct the coach onto a ferry by mistake. The whole class misses a week of school. Your parents are not happy.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
        },
        {
            "label": "Get everyone singing",
            "key": "start_a_sing_song",
            "description": "Keep everyone cheerful. It's going to be a long day.",
            "critical_success": "Your singing is so good that Clive stops the coach to film it. It becomes the school's official song.",
            "success": "The whole coach joins in. Even the teacher wakes up and sings. Best school trip ever.",
            "mild_success": "Some people join in. The rest put their headphones on.",
            "mild_failure": "Nobody joins in. You sing the whole of a pop song alone. It's a long song.",
            "failure": "Clive gets so emotional he drives into a hedge.",
            "critical_failure": "Your singing wakes the teacher, who gives you detention for the rest of term.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_ferry_karaoke",
                                "option": "sing_a_power_ballad",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You sing the ferry song. The whole coach joins in, and even the teacher wakes up to do the high part.",
                    "mild_success": "Half the coach knows your ferry song. The other half learns it, against their will.",
                    "failure": "The big high note sends Clive into a hedge. It went better at sea.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_ferry_karaoke",
                                "option": "do_a_duet_with_the_host",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You sing the ferry song. The whole coach joins in, and even the teacher wakes up to do the high part.",
                    "mild_success": "Half the coach knows your ferry song. The other half learns it, against their will.",
                    "failure": "The big high note sends Clive into a hedge. It went better at sea.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_ferry_karaoke",
                                "option": "sing_a_sea_shanty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You sing the ferry song. The whole coach joins in, and even the teacher wakes up to do the high part.",
                    "mild_success": "Half the coach knows your ferry song. The other half learns it, against their will.",
                    "failure": "The big high note sends Clive into a hedge. It went better at sea.",
                },
            ],
        },
        {
            "label": "Climb onto the roof for signal",
            "description": "One bar. You just need one bar.",
            "critical_success": "You get four bars, call for help, and a helicopter arrives with sandwiches. You're a legend at school.",
            "success": "You get a signal, find the way and climb back down to cheers.",
            "mild_success": "One bar. Enough for a text. Help arrives in a few hours.",
            "mild_failure": "No signal, and you get stuck up there until the coach stops.",
            "failure": "Clive starts the coach while you're still on the roof. You hold on for dear life.",
            "critical_failure": "Clive goes under a low bridge while you're still on the roof.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Went looking for phone signal on the roof of a school coach",
        },
        {
            "label": "Go back to sleep",
            "description": "Not your problem. You're a child, technically.",
            "critical_success": "You wake up at the museum. Somehow, everything sorted itself out. You had a lovely dream about a llama.",
            "success": "You sleep through the whole thing and wake up rested and happy.",
            "mild_success": "You sleep, but drool on the person next to you. They forgive you. Eventually.",
            "mild_failure": "You wake up with a moustache drawn on your face.",
            "failure": "You wake up alone on the coach in a field. Everyone has gone to look for help.",
            "critical_failure": "You sleep through the whole trip and get left behind at a motorway service station overnight.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
        {
            "label": "Offer Clive your dad's short cut",
            "description": "Your family argued about it all the way to your cousin's.",
            "critical_success": "The short cut is real. You arrive before you set off, roughly, and Clive asks for your dad's autograph.",
            "success": "It mostly works. You reach the museum and tell everyone about it for a month.",
            "mild_success": "It works in the end, with a detour past a very small boy on a bike.",
            "mild_failure": "It is the same dead end. The same boy is there.",
            "failure": "The sat nav from home was right all along. You are in a quarry.",
            "critical_failure": "Clive takes the short cut with so much passion that the coach is now part of a hedge.",
            "conditions": {"happened": [{"event": "family_sat_nav_row"}]},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
