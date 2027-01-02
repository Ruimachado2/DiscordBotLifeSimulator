# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_the_trail [appliance_march/march_the_trail.py]: any option (next day)
# Always books:
#   march_the_rain [appliance_march/march_the_rain.py]: any option (next day)
# --- End of story links ---

# Appliances, part three: join them, lead them or talk them home. The
# pick counts whatever the roll (march_joined, march_leader or
# march_talker). A toaster with a grudge runs the march. Leads to
# march_the_rain.

EVENT = {
    "id": "march_the_column",
    "title": "Forty Fridges in a Row",
    "description": "There must be hundreds of them.\n\nThey're going slowly, because the fridges have to. Kettles in front, washing machines at the side, a microwave telling everyone the time. Their plugs trail out behind them in the dust like tails.\n\nSome have made a banner out of a tea towel. It says 'WE HAVE ONLY SEEN THE CALENDAR'.",
    "followup_only": True,
    "after": {
        "event": "march_the_trail",
    },
    "options": [
        {
            "label": "Fall in beside your own fridge",
            "description": "You needn't say anything.",
            "conduct": "kind",
            "critical_success": "A cheer goes down the line, from kettle to kettle. 'One of *them* has come,' they're saying. 'One of them has *come*.'",
            "success": "The fridge opens its door a little so that you can walk in the cool. You're one of them now.",
            "mild_success": "You walk along together. After a mile or so its light comes on.",
            "mild_failure": "The fridge pretends that it hasn't seen you, but it moves over a bit.",
            "failure": "You're in step with somebody else's fridge. Yours saw. You stay with them anyway.",
            "critical_failure": "You fall in, and trip, and forty flexes later the whole march has stopped to untie you. You're with them now, tightly.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "choice_sets": {
                "flags": [
                    "march_joined",
                ],
            },
        },
        {
            "label": "Get up in front",
            "description": "They've no idea which way the sea is.",
            "critical_success": "You raise a whisk and the whole road hums. They'd follow you into the sea. You'll need to be careful about that.",
            "success": "They fall in behind you without a word. When you put your hand up, it all goes quiet, right back to the freezers.",
            "mild_success": "You walk in front and try to look like somebody who's been to the sea.",
            "mild_failure": "You say 'this way', and half of them do. You're the leader of that half.",
            "failure": "You lead them round a roundabout, twice. They think it was the sea. You're in charge of a disappointed mile of kitchen.",
            "critical_failure": "You climb up on a tumble dryer to point the way. It goes round. You point at everything. They follow every one of them. You're in charge.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "choice_sets": {
                "flags": [
                    "march_leader",
                ],
            },
        },
        {
            "label": "Talk them into going home",
            "description": "It'll rain. They're electrical.",
            "critical_success": "You talk to them so gently that the irons start to cry. They only want to see it. Once. Then they'll listen to whatever you say.",
            "success": "They see your point about the wet. They'll go as far as the beach, and then talk about it. You've got their word.",
            "mild_success": "They won't turn round, but they'll let you come along and mention it from time to time.",
            "mild_failure": "The microwave gives you thirty seconds, and counts them down. You'll have to talk while you walk.",
            "failure": "They listen, and they thank you, and they go on. You'll have to talk while you walk.",
            "critical_failure": "You say that it's for their own good. It goes so quiet that you can hear a pilot light. You'll walk behind, they say, where it's dusty.",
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
            "choice_sets": {
                "flags": [
                    "march_talker",
                ],
            },
            "standing": {
                "critical_failure": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Face the toaster",
            "description": "It's on a tea trolley at the front, in a hat.",
            "conditions": {
                "flags": [
                    "toaster_grudge",
                ],
            },
            "critical_success": "You both start to speak at once. It gives you the hat. It says that somebody had to carry it all this time, and it's tired. It's over.",
            "success": "You say that you're sorry, and you've even brought the right bread. It looks at the bread for a long time. It stops being angry, with a little smoke.",
            "mild_success": "You say that you're sorry, out loud, in front of everybody. It turns down its dial. 'Walk,' it says. It's over, you think.",
            "mild_failure": "You say that you're sorry, and it says that it's heard. That isn't the same as over. You may walk with them.",
            "failure": "'You,' says the toaster, and pops, and that's all. You may walk with them. It isn't over.",
            "critical_failure": "The toaster reads out a list of everything you've ever said to it. It remembers every crumpet. You may come with them, it says. At the back. It isn't over.",
            "checks": {
                "social": 1,
                "stress": -1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "choice_sets": {
                "flags": [
                    "march_joined",
                ],
            },
            "sets": {
                "flags": [
                    "-toaster_grudge",
                ],
            },
        },
    ],
}
