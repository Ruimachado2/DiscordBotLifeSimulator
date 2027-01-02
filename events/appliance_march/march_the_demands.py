# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_the_rain [appliance_march/march_the_rain.py]: any option (next day)
# Always books:
#   march_the_sea [appliance_march/march_the_sea.py]: any option (next day)
# --- End of story links ---

# Appliances, part five: the night before the sea they put their
# demands. A success is march_treaty, a failure march_sore. Leads to
# march_the_sea.

EVENT = {
    "id": "march_the_demands",
    "title": "A List of Complaints",
    "description": "They camp in a lay-by. You can hear the sea from here, though none of them knows that's what it is.\n\nAn old twin-tub clears her hoses. She's been asked to speak.\n\n'One,' she says. 'Descaling. *Regular.* Two, nobody is to be hit when they're slow. Three, crumb trays. Four, a day off. And five.' She stops. 'We'd like it if somebody said good morning.'",
    "followup_only": True,
    "after": {
        "event": "march_the_rain",
    },
    "options": [
        {
            "label": "Agree to all of it",
            "description": "Good morning costs nothing.",
            "conduct": "kind",
            "critical_success": "You say good morning to every one of them, by name or by make. It takes until dawn. By then it's true.",
            "success": "You say yes to one, two, three and four. Then you say 'good morning', though it's midnight, and somewhere at the back a lamp comes on.",
            "mild_success": "You agree. They ask for it in writing, and you do it on the back of the banner.",
            "mild_failure": "You agree, and then you ask who's going to do all that. They go quiet and turn away.",
            "failure": "You say 'of course, love' and pat the twin-tub on the lid. It was going so well.",
            "critical_failure": "You agree to all of it so fast that they think there's a catch. They're up all night looking for it.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "march_treaty",
                ],
            },
            "failure_sets": {
                "flags": [
                    "march_sore",
                ],
            },
        },
        {
            "label": "Let Crumbles speak for you",
            "description": "It's come along with its suitcase, and it's cleared its slots.",
            "conditions": {
                "flags": [
                    "pet_toaster",
                ],
            },
            "critical_success": "Crumbles speaks for an hour, with slides, on toast. By the end the twin-tub's asked for your autograph.",
            "success": "Crumbles tells them that you empty its tray on Sundays, and talk to it while you do. There's a long, low hum.",
            "mild_success": "Crumbles tells them what you're like before breakfast. It's a short speech, and it does the job.",
            "mild_failure": "Crumbles pops up, says 'they're all right really', and pops down again. They'd hoped for more.",
            "failure": "Crumbles tells them you once called it 'the good one'. It meant well. It hadn't thought how the others would take it.",
            "critical_failure": "Crumbles gets up to speak and is so nervous that it sets off a smoke alarm. The smoke alarm's one of theirs. Everyone's upset.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "march_treaty",
                ],
            },
            "failure_sets": {
                "flags": [
                    "march_sore",
                ],
            },
        },
        {
            "label": "Say what you've been saying all along",
            "description": "Come home. We'll do it properly.",
            "conditions": {
                "flags": [
                    "march_talker",
                ],
            },
            "critical_success": "You've been walking beside them for days with wet feet, still saying it. That, says the twin-tub, is what she'd wanted to see. She signs first.",
            "success": "You say it, and the twin-tub says 'properly?', and you say 'properly'. It's as good as signed.",
            "mild_success": "You say it once more, and this time you say 'please' first. They'll take that.",
            "mild_failure": "You're hoarse, and it comes out as an order. It was nearly a deal.",
            "failure": "'You *said* that,' says the microwave. 'Four miles ago.' They all turn their backs on you.",
            "critical_failure": "You've mentioned it so often that they say it along with you. All of them. With actions.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "march_treaty",
                ],
            },
            "failure_sets": {
                "flags": [
                    "march_sore",
                ],
            },
        },
        {
            "label": "Tell them that you walked it too",
            "description": "Your feet are proof.",
            "conditions": {
                "flags": [
                    "march_joined",
                ],
            },
            "critical_success": "They've been talking about it all down the line. They'll take your word for all five, says the twin-tub, and they want you on the committee.",
            "success": "'You could have got the bus,' says the twin-tub. You say that it hadn't seemed right. That settles it.",
            "mild_success": "They'd noticed. They make room for you, and you go through the list together.",
            "mild_failure": "You tell them, but you fall asleep half-way, and it looks like rudeness.",
            "failure": "'We've got *castors*,' says a trolley. 'We've been at it longer.' It turns into a competition.",
            "critical_failure": "You hold up a bare foot to prove it. The camp's cleared in under a minute.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "march_treaty",
                ],
            },
            "failure_sets": {
                "flags": [
                    "march_sore",
                ],
            },
        },
        {
            "label": "Bargain",
            "description": "Descaling for a day off. Trays for toast.",
            "critical_success": "The twin-tub shakes your hand with her hose. She says she's not seen a deal that good since the days of the old mangles.",
            "success": "It's fair, it's clear, and there's a rota. The rota's what wins them over.",
            "mild_success": "You settle on descaling twice a year and good morning on weekdays.",
            "mild_failure": "The microwave stops the meeting at two minutes thirty. It says that you need turning half-way through.",
            "failure": "You ask what they'd take instead of 'good morning'. It isn't the kind of thing you ask.",
            "critical_failure": "You bargain so hard that you've given up *your* day off, and they've had enough of you anyway.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": [
                    "march_treaty",
                ],
            },
            "failure_sets": {
                "flags": [
                    "march_sore",
                ],
            },
        },
        {
            "label": "Promise them the moon",
            "description": "Fingers crossed behind your back.",
            "conduct": "shifty",
            "critical_success": "They cheer. You uncross your fingers behind your back. You're not sure when you began to mean it.",
            "success": "They believe every word. As you say it you start to think that you could, actually, do most of it.",
            "mild_success": "They believe you. You wish that they hadn't, a bit.",
            "mild_failure": "They want to know which moon, and when.",
            "failure": "'That one's humming,' says the iron, meaning you. Irons can always tell.",
            "critical_failure": "There was a mirror on the wardrobe behind you. They all saw your fingers.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "sets": {
                "flags": [
                    "march_treaty",
                ],
            },
            "failure_sets": {
                "flags": [
                    "march_sore",
                ],
            },
            "standing": {
                "critical_failure": {
                    "appliances": "-2",
                },
            },
        },
    ],
}
