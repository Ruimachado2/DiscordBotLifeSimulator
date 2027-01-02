# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_crossfire [street_war/war_crossfire.py]: any option (next day)
#   war_liaison [street_war/war_liaison.py]: any option (next day)
#   war_muster [street_war/war_muster.py]: any option (next day)
#   war_summit [street_war/war_summit.py]: any option (next day)
# Always books:
#   war_arms_race [street_war/war_arms_race.py]: any option (next day)
# --- End of story links ---

# The Street War, part four (after any of the four middle cards): somebody
# finds the glowing review that started it all. A failure here sets
# war_culprit (the character is blamed), which later cards and the endings
# notice. Leads to war_arms_race.

EVENT = {
    "id": "war_leak",
    "title": "Who Left the Five-Star Review?",
    "description": (
        "A sheet of paper has been pinned to the notice board in the village hall, and "
        "another, identical, on the notice board in the saucer. It's a customer survey. "
        "It says 'TEN OUT OF TEN, LOVELY PLANET'. It has your name on it.\n\n"
        "Underneath, in red pen, someone has written: 'THIS IS WHY THEY CAME.' Underneath "
        "that, in green, someone else has written the same thing, but in a different "
        "language, and with a smiley face."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Confess and apologise to everyone",
            "conduct": "honest",
            "description": "It's awful, but it's the truth. The aliens did ask. You did say ten.",
            "critical_success": "You confess in the village hall, then in the saucer. Both sides are so shocked at an honest person that they forgive you on the spot. You get applause from both sides.",
            "success": "You own up, with a small speech. People are cross, then quiet, then, in the end, impressed.",
            "mild_success": "You own up. A few people forgive you, and the rest are going to need time. It's a start.",
            "mild_failure": "You own up, but you cry a lot. It's hard to forgive someone who's crying like that. Half the street blames you.",
            "failure": "You own up, and the whole street blames you. Znarf is also quite cross, and the whole saucer follows.",
            "critical_failure": "You own up with a prepared slideshow. It has a typo in the title. You're blamed, and the typo is, too.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"flags": ["war_culprit"], "rep": {"neighbours": "-1"}},
            "followup": {"event": "war_arms_race", "in_days": 1},
            "failure_followup": {"event": "war_arms_race", "in_days": 1},
        },
        {
            "label": "Blame the council",
            "conduct": "shifty",
            "description": "They're always responsible for something. This is as good as anything.",
            "critical_success": "Everyone is convinced it was the council, and the council is so upset that it forms a committee to deal with its own guilt. Nobody looks at you again.",
            "success": "The street agrees it was probably the council. The aliens agree that it was probably the council. There's finally something that everyone agrees on.",
            "mild_success": "It's a good try. Some believe you, some blame the council out of habit. It's good enough.",
            "mild_failure": "You blame the council, but a councillor is in the room, and she has your address.",
            "failure": "The council produces a handwriting expert. It is, unfortunately, a very good one.",
            "critical_failure": "The council produces a handwriting expert, a witness and a camera picture of you at the survey desk, smiling.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["war_culprit"], "rep": {"council": "-1"}},
            "followup": {"event": "war_arms_race", "in_days": 1},
            "failure_followup": {"event": "war_arms_race", "in_days": 1},
        },
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "That could be anybody's handwriting. It's a very common name.",
            "critical_success": "You deny so convincingly that you convince yourself. The paper is declared a fake, and you're offered an apology.",
            "success": "You deny it, with a raised eyebrow and a good frown. Enough people believe you.",
            "mild_success": "You deny it, and they half believe you. 'Probably a coincidence,' says someone, uncertainly.",
            "mild_failure": "You deny it, but your name is on it, in your own handwriting. It's not a good defence.",
            "failure": "You deny it, and Znarf plays a video. The video is a recording of you, saying the review aloud, with a very big grin.",
            "critical_failure": "You deny it, and the saucer plays the recording over the village loudspeakers. Everyone has now heard you say 'lovely planet'.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "failure_sets": {"flags": ["war_culprit"], "rep": {"neighbours": "-1"}},
            "followup": {"event": "war_arms_race", "in_days": 1},
            "failure_followup": {"event": "war_arms_race", "in_days": 1},
            "critical_failure_effects": {"social": -40},
        },
        {
            "label": "Say it was a team effort",
            "description": "A lot of people wrote reviews. Most of them were just less enthusiastic.",
            "difficulty": "hard",
            "critical_success": "You convince the street that everyone gave a good review at some point. They remember doing it. It's the new truth. Nobody is to blame, and so everybody is.",
            "success": "You name every single person who's said something nice about the planet. It's a long list. The blame is spread evenly, like jam.",
            "mild_success": "People accept it was a 'collective mistake', in the voice of someone who wasn't there.",
            "mild_failure": "Nobody can remember saying anything nice about the planet. They did, however, notice you did.",
            "failure": "You name twelve people. Eleven are furious, and the twelfth was in Spain at the time.",
            "critical_failure": "You name Mr Pemberton, who did once say 'not bad' about a pigeon. He's very angry.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": 20, "social": "-M"},
            "failure_sets": {"flags": ["war_culprit"], "rep": {"neighbours": "-2"}},
            "followup": {"event": "war_arms_race", "in_days": 1},
            "failure_followup": {"event": "war_arms_race", "in_days": 1},
        },
    ],
}
