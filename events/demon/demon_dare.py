# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   demon_pib_postcard [demon/pib_postcard.py]: dare_him_back on a win (in 10 to 30 days), if its conditions hold
# --- End of story links ---

# Pib, the mischievous demon (data/demon.py), dares the character.

EVENT = {
    "id": "demon_dare",
    "title": "Pib Dares You",
    "description": (
        "Pib is hanging upside down from the light fitting. 'You're boring,' he says. "
        "'Boring, boring, boring. I dare you to do something. Anything! If you impress "
        "me, I'll leave. Promise.' He crosses his fingers behind his back, then "
        "uncrosses them, because you saw."
    ),
    "conditions": {"flags": ["demon_haunting"]},
    "options": [
        {
            "label": "Jump off the shed roof",
            "description": "Into the paddling pool. From a great height.",
            "critical_success": "A perfect swan dive into the paddling pool. Pib applauds with all his little hands, says 'fine, you're interesting', and leaves.",
            "success": "SPLASH. You land it. Pib is impressed despite himself, and goes off to find someone duller.",
            "mild_success": "You land half in the pool and half in the hedge. Pib laughs so much he agrees to leave.",
            "mild_failure": "You land in the hedge. Only the hedge. Pib stays to watch you get out.",
            "failure": "You land on the patio. Pib pulls a pained face, which is worse than laughing.",
            "critical_failure": "You land on the patio, very hard.",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["-demon_haunting"]},
            "deadly": "Jumped off a shed roof on a demon's dare",
        },
        {
            "label": "Sing in the town square",
            "description": "Loudly. With feeling. At noon.",
            "critical_success": "You sing so beautifully that a crowd gathers and someone offers you a record deal. Pib, moved to tears, quietly leaves.",
            "success": "You sing a big love song at the top of your voice. People clap. Pib says 'that'll do' and goes.",
            "mild_success": "You sing badly but bravely. Pib respects the bravery and leaves.",
            "mild_failure": "You freeze after the first line. Pib finishes the song for you. Badly.",
            "failure": "You sing, everyone leaves, and a pigeon is sick.",
            "critical_failure": "You sing, and it's filmed, and it's everywhere by teatime.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": 15},
            "sets": {"flags": ["-demon_haunting"]},
        },
        {
            "label": "Dare him back",
            "description": "'I dare YOU to go back where you came from.'",
            "critical_success": "Pib can't resist a dare. He goes back where he came from, shouting 'that's not FAIR' all the way down.",
            "success": "Pib hesitates, then accepts the dare, because rules are rules. He's gone.",
            "mild_success": "He tries to argue, but a dare's a dare. He goes, slowly, sulking.",
            "mild_failure": "He says 'double dare' and you don't know what that means.",
            "failure": "He dares you to eat a spoonful of mustard. You do. He still doesn't leave.",
            "critical_failure": "He dares you back, triple, and somehow you end up owing him a pony.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-demon_haunting", "banished_pib"]},
        },
        {
            "label": "Refuse to be dared",
            "description": "'I'm not doing anything. I'm watching telly.'",
            "critical_success": "You watch telly so calmly that Pib gets bored and joins you. It's actually quite nice.",
            "success": "You ignore him all evening. He sulks in the corner. It's peaceful, for once.",
            "mild_success": "He changes the channel every five minutes, but you hold firm.",
            "mild_failure": "He hides the remote, then the telly.",
            "failure": "He dares the telly instead. The telly does it. The telly is broken.",
            "critical_failure": "He calls you 'chicken' so many times you start to cluck in your sleep.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
        {
            "label": "Juggle on the unicycle",
            "description": "Let's see boring do THIS.",
            "critical_success": "Unicycle, three eggs, a cabbage and, at the end, Pib. He lands, stunned, and declares he's seen it all. He goes.",
            "success": "Pib watches with his mouth open, then packs his bag. 'Fine,' he says. 'Not boring.'",
            "mild_success": "He's impressed enough to go, but only after an encore. You wobble until midnight, and he waves from the gate.",
            "mild_failure": "You drop an egg on him. He finds it hilarious and stays.",
            "failure": "He asks to learn. Now there's a demon on a unicycle indoors.",
            "critical_failure": "You go through the telly.",
            "conditions": {
                "experiences": ["juggling"],
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "sets": {
                "flags": ["-demon_haunting"],
            },
        },
    ],
}
