# Truth or Dare Got Out of Hand

EVENT = {
    "id": "friend_dare_escalation",
    "stages": ["teen", "young_adult"],
    "title": "Truth or Dare Got Out of Hand",
    "description": (
        "It started with eating a spoonful of mustard. Then licking a "
        "lamppost. Now, four hours later, the dares have reached a level "
        "of ambition usually reserved for space programmes.\n\n"
        "Your mates are chanting your name. The next dare is on a napkin, "
        "folded very small."
    ),
    "options": [
        {
            "label": "Swim the canal at midnight",
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "The stamina from that 10K carries you across. Your mates carry you home on their shoulders.",
                    "mild_failure": "Halfway over you discover running and swimming are different. A barge gives you a lift, to jeers.",
                }
            ],
            "description": "Something lives in there. Everyone knows.",
            "critical_success": "You swim it in record time and come out holding a lost trophy from 1983. The town gives you a little parade.",
            "success": "You make it across, soaked and triumphant. Your mates carry you home on their shoulders.",
            "mild_success": "You make it, but something brushes your foot halfway. You won't talk about it.",
            "mild_failure": "You get halfway and a heron stares you down. You turn back, wet through and defeated.",
            "failure": "The giant pike that lives under the bridge is very real, very territorial, and very wet.",
            "critical_failure": "The canal pike drags you down to its kingdom of shopping trolleys. It's quite a soggy kingdom.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "failure_sets": {"flags": ["mood_soggy"]},
            "deadly": "Taken by the legendary canal pike on a dare",
        },
        {
            "label": "Pick truth instead",
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "Your truth is that you're daft about {partner}. Everyone says 'aww', then pretends they didn't. The dares calm down.",
                    "failure": "Your truth is about {partner}'s snoring, and it gets back to {partner} before you do.",
                }
            ],
            "description": "Coward's choice. Or is it?",
            "critical_success": "Your truth is so funny that everyone forgets about dares. It becomes the group's favourite story for ever.",
            "success": "Your truth is sweet and a bit surprising. Everyone hugs. The dares calm down.",
            "mild_success": "You tell a mildly embarrassing truth. They laugh, then move on to someone else.",
            "mild_failure": "You admit who you fancy. That person is in the room. That person is silent.",
            "failure": "Your truth comes out wrong and accidentally insults three people at once.",
            "critical_failure": "You reveal a secret about someone else by mistake. The game ends. So do two friendships.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Dare them back, bigger",
            "description": "Escalate. Always escalate.",
            "critical_success": "Your counter-dare is so outrageous that everyone refuses, and you're crowned Dare Champion for life.",
            "success": "They do your dare, and it's hilarious. You're the one doing the laughing now.",
            "mild_success": "They do a watered-down version. It's still quite funny.",
            "mild_failure": "They do it brilliantly, then dare you something worse. You're back where you started.",
            "failure": "Your dare goes too far. They all leave, and it's your house, so now you're tidying up alone.",
            "critical_failure": "Someone does your dare and gets the whole group banned from the town centre. They know whose idea it was.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Go home",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "friend_dare_escalation",
                                "option": "swim_the_canal_at_midnight",
                                "outcome": ["failure", "critical_failure"],
                            }
                        ]
                    },
                    "success": "You've met the canal pike once. You go home. Your mates text you photos of their disasters and you feel very wise.",
                    "failure": "On the walk home you take the towpath out of habit. Something large splashes at you, personally.",
                }
            ],
            "description": "You have a curfew. And sense.",
            "critical_success": "You get home, have toast and sleep like a baby. Next day, everyone else is in trouble and you're not.",
            "success": "A calm night at home. Your mates text you photos of their disasters. You feel very wise.",
            "mild_success": "You go home, but miss the funniest moment of the year. You hear about it for months.",
            "mild_failure": "You leave, and they rename the group chat 'one fewer chicken'.",
            "failure": "On the walk home, you get dared by a fox. You lose.",
            "critical_failure": "You sneak in so badly you wake the whole house. Everyone is crosser than any dare could have made them.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
        },
        {
            "label": "Do the dare on a unicycle, juggling",
            "description": "Raise it before they can.",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "You juggle three traffic cones round the car park and nobody ever dares you again. There is no higher dare.",
            "success": "You wobble round in triumph. The napkin is put away, unread.",
            "mild_success": "You drop one club and keep the dignity. Mostly.",
            "mild_failure": "The unicycle has other ideas and takes you into a hedge.",
            "failure": "You drop a cone on the dare-master's foot. He invents a harsher napkin.",
            "critical_failure": "You pedal straight into the canal, still juggling. The pike applauds.",
            "checks": {"fitness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
