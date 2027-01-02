# A Text From Future You

EVENT = {
    "id": "time_future_text",
    "stages": ["teen", "young_adult"],
    "weight": 0.6,
    "title": "A Text From Future You",
    "description": "Your phone buzzes. The number is yours. The message is from you, sent from forty years in the future:\n\n\"IMPORTANT. Whatever you do, do NOT eat the\" — and then nothing. The signal's gone. You're holding a sandwich.",
    "options": [
        {
            "label": "Don't eat anything ever again",
            "description": "Safety first.",
            "critical_success": "You skip one snack, nothing bad happens, and you feel very good about yourself. Future-you texts a thumbs up.",
            "success": "You go carefully for a day and nothing terrible happens. Maybe that was it.",
            "mild_success": "You last until lunch and eat a biscuit in a panic. Nothing happens. Probably.",
            "mild_failure": "You get very hungry and very grumpy. Your friends ask what's wrong. You can't explain.",
            "failure": "You faint in the middle of the high street from hunger. Someone gives you a biscuit. It's fine.",
            "critical_failure": "You don't eat for a whole day, faint, and land face-first in a trifle. Was it the trifle? You'll never know.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+XS"},
        },
        {
            "label": "Text back",
            "description": "What do you mean, the WHAT?",
            "critical_success": 'Future-you texts back: "the last biscuit. trust me". You don\'t, and that turns out to change everything for the better.',
            "success": "Future-you texts back a long list of advice. Most of it is about pensions, but some of it is useful.",
            "mild_success": 'Future-you texts back: "just be nice to people". Lovely, but vague.',
            "mild_failure": 'Future-you texts back: "who is this". That\'s worrying.',
            "failure": "Your phone bill arrives with a charge for texting the year 2066. It's massive.",
            "critical_failure": "Future-you texts back: \"oh no. you already did\". That's all. That's all you ever get.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-M"},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "You've been in that microwave: you know how this works. Future-you texts back a long list, mostly pensions, and one very good tip.",
                    "failure": "Future-you texts: 'This is about the microwave, isn't it?' followed by a bill for texting the year 2066.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_postie_your_reply",
                                "option": "read_it_as_if_it_s_new",
                                "outcome": "win",
                            }
                        ],
                        "cast": {"postie": "met"},
                    },
                    "success": "You've had post from yourself before, by way of {postie}, so you know to be polite. A long list of advice comes back, mostly pensions, and some of it is very kind.",
                    "failure": "You've had post from yourself before and it came free. This comes with a phone bill for texting the year 2066.",
                },
            ],
        },
        {
            "label": "Eat the sandwich anyway",
            "description": "It's a nice sandwich.",
            "critical_success": "It's the best sandwich of your life. Future-you texts: \"wait, you ate it? oh that's fine then. enjoy\".",
            "success": "It's a nice sandwich. Nothing happens. You decide future-you meant something else.",
            "mild_success": "It's a nice sandwich, but you keep waiting for something to happen for the rest of the day.",
            "mild_failure": "The sandwich has mustard in it. Future-you was right to warn you.",
            "failure": "You get hiccups for a week and somehow know it's your own fault.",
            "critical_failure": 'Future-you texts: "WHY". Then nothing ever again. You\'ve never felt so judged by yourself.',
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Show your friends",
            "description": "Somebody needs to see this.",
            "critical_success": "Everyone's amazed. Your friends start asking future-you for exam answers, and they're all right.",
            "success": "Your friends think it's amazing and spend all day guessing what you shouldn't eat.",
            "mild_success": "Half of them believe you. The other half think you've changed your own contact name.",
            "mild_failure": "They think it's a prank and start sending you fake texts from 'future you'.",
            "failure": 'Everyone gets a text from their future self the next day, all saying "stop listening to them".',
            "critical_failure": "Your friends spend a week trying to get you to eat everything that exists, just to see.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
