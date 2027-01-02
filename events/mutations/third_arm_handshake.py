# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mutation_third_arm_handshake [mutations/after_mutation_third_arm_handshake.py]: make_a_joke_about_it_first on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Only for a character with a third arm.

EVENT = {
    "id": "mutation_third_arm_handshake",
    "title": "The Three-Handed Handshake",
    "description": (
        "You've been invited to a very important meeting. Everyone in the room is "
        "wearing a suit, and every single one of them wants to shake your hand.\n\n"
        "You have three. They are all looking at your third one."
    ),
    "conditions": {"flags": ["mut_third_arm"]},
    "weight": 3,
    "options": [
        {
            "label": "Shake hands with three people at once",
            "description": "Efficiency. They'll respect efficiency.",
            "critical_success": "You shake three hands at once, firmly and warmly. The room is stunned, then delighted. The chairwoman says it's the most productive greeting she's ever had.",
            "success": "Three handshakes in one go. It's odd, but it's quick, and they like quick. You get straight down to business.",
            "mild_success": "Two of the handshakes go well. The third man gets the hand that was holding your biscuit.",
            "mild_failure": "Your arms cross over somewhere in the middle and you end up shaking hands with yourself.",
            "failure": "All three hands grip too hard at once. Three important people leave with three sore hands and one opinion of you.",
            "critical_failure": "Your third arm panics and pulls the chairwoman into a hug. It won't let go. Security is very kind about it.",
            "checks": {"social": 1, "health": 1},
            "effects": {"social": "+M", "money": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Hide the third arm up your jumper",
            "description": "Two arms. Totally normal. Nothing to see.",
            "critical_success": "Nobody notices a thing. Under your jumper, your third arm quietly takes notes for you. They're excellent notes.",
            "success": "The meeting goes fine. You look a bit lumpy, but people are too polite to say.",
            "mild_success": "The arm stays hidden, though it fidgets. Someone asks if you've got a cat up there.",
            "mild_failure": "Your third arm gets bored and starts tickling you. You giggle all through the talk about money.",
            "failure": "The arm escapes through the neck of your jumper and waves at everyone. Hiding it has made it much, much weirder.",
            "critical_failure": "Your third arm reaches out from under the jumper and takes the last biscuit off the chairwoman's plate. Everyone saw.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 20, "social": "-S"},
        },
        {
            "label": "Make the tea for everyone, three cups at a time",
            "description": "Show them what you can do.",
            "critical_success": "You make twelve cups of tea in four trips without spilling a drop. They offer you a job on the spot, mostly in tea.",
            "success": "The tea is perfect and fast. Everyone is impressed, and you've made a room full of friends.",
            "mild_success": "The tea is good, but you forgot who wanted sugar. Your third arm takes the blame.",
            "mild_failure": "You carry three cups, which is fine, and a fourth on your head, which is not.",
            "failure": "Tea goes everywhere. Mostly on the money report. Some on the woman in charge.",
            "critical_failure": "All three hands drop their cups at once. The carpet is ruined and someone has to go to A&E with a scalded ankle. You pay for the carpet.",
            "checks": {"health": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"money": "-M", "social": "-S"},
        },
        {
            "label": "Make a joke about it first",
            "description": "Get in before they do.",
            "critical_success": "'I'm here to lend a hand. Or three.' The room roars. You are the star of the meeting, and of the Christmas party.",
            "success": "Your joke lands. Everyone relaxes, and the arm stops being the only thing they look at.",
            "mild_success": "A few polite chuckles. One man laughs so late that it's a bit worrying.",
            "mild_failure": "Silence. Then someone says 'that's not funny, my uncle has three arms'. He doesn't.",
            "failure": "The joke goes so badly that you try a second one. The second is worse.",
            "critical_failure": "You do all of your jokes, one after the other, for twenty minutes. Nobody asked. The meeting is cancelled.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "mutation_support_group"}]},
                    "success": "You open with the man with antlers from Mutants Anonymous. Everyone relaxes, and the arm stops being the only thing they look at.",
                    "failure": "It turns out antler stories only work at Mutants Anonymous, where they have antlers.",
                }
            ],
        },
    ],
}
