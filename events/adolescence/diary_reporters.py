# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_gossiping_diary [adolescence/gossiping_diary.py]: write_fake_secrets_in_it on extreme failure (next day)
# --- End of story links ---

# The reporters on the lawn (after rebel_gossiping_diary, "Write fake secrets in it",
# natural 1): somebody believed the royalty lie. One reporter, Gary, may
# stay for good (events/cast/reporter_*.py).

EVENT = {
    "id": "rebel_diary_reporters",
    "title": "Reporters on the Lawn",
    "description": (
        "They're still there. Three reporters, a van with a dish on top, and a man in a "
        "very small crown who says he is 'your cousin, the Duke'. He is not.\n\n"
        "Your mum has put the good biscuits out. Someone is shouting your name, "
        "followed by 'Your Highness?'."
    ),
    "after": {
        "event": "rebel_gossiping_diary",
        "option": "write_fake_secrets_in_it",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "options": [
        {
            "label": "Admit it was a lie",
            "conduct": "honest",
            "description": "Honesty. Loudly, on the lawn.",
            "critical_success": "Your apology is so charming it runs on the evening news. The nation forgives you, and the Duke is quietly escorted home.",
            "success": "You come clean. The reporters sigh, pack up and file a story about 'a very honest teenager'.",
            "mild_success": "Most of them leave. One stays: Gary the reporter. He is sure your denial is part of the cover-up, and he has already bought a second notebook.",
            "mild_failure": "Nobody believes you. 'Exactly what a royal would say,' says a reporter, writing it down.",
            "failure": "You admit it was a lie. They print that you are 'in hiding from the throne'.",
            "critical_failure": "The truth comes out, and so does your Year 9 diary. The reporters read it aloud, with voices. The neighbours, who had vans on their drives all day over a lie, are not impressed.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "mild_success_sets": {"cast": {"reporter": "+0"}},
            "critical_failure_sets": {"rep": {"neighbours": "-2"}},
        },
        {
            "label": "Play the part",
            "description": "Wave. Say something regal. Commit.",
            "critical_success": "You wave from the doorstep and say 'Thank you, my people.' The whole street cheers, the neighbours loudest of all. A baker sends a cake shaped like a crown.",
            "success": "A polite nod, something about 'royal duties abroad' and the reporters love you.",
            "mild_success": "You get through it, though you promise to open a hospital you don't have.",
            "mild_failure": "You curtsey the wrong way and a reporter asks why you do things so differently from other royals.",
            "failure": "A reporter asks the name of your kingdom. You say 'Peru', and it is in the paper by the evening.",
            "critical_failure": "You declare war on the neighbouring street by accident. Old Ron takes it very seriously, and so do the rest of the neighbours.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M", "money": "+XS"},
            "failure_effects": {"social": "-M", "stress": "+M"},
            "critical_success_sets": {"rep": {"neighbours": "+2"}},
            "critical_failure_sets": {"rep": {"neighbours": "-2"}},
        },
        {
            "label": "Sneak out the back",
            "description": "Over the fence, past the bins.",
            "critical_success": "You slip away so smoothly that the reporters spend the day interviewing a very surprised cat in your place.",
            "success": "Over the fence, down the alley, gone. You spend the day at a friend's, in peace.",
            "mild_success": "You get away, but they photograph your bins and make them look suspicious.",
            "mild_failure": "The fence breaks. You are photographed upside down, in a hedge.",
            "failure": "The back garden has a reporter in it too. He was waiting in the hedge.",
            "critical_failure": "You land in the neighbour's pond. The headline is 'ROYAL IN POND'. It is the front page.",
            "checks": {"fitness": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"health": -20, "social": -25},
        },
        {
            "label": "Let your mum handle it",
            "description": "She has been waiting for this her whole life.",
            "critical_success": "Your mum gives a flawless interview as the royal mother. The reporters leave with biscuits and her recipe for flapjacks.",
            "success": "Your mum shuts the door like a queen and the reporters leave her alone.",
            "mild_success": "Your mum enjoys it far too much, but the lawn is clear by dinner.",
            "mild_failure": "Your mum tells them about your fear of geese. It is exclusive.",
            "failure": "Your mum is delighted to be a royal mother and tells everyone, for a fee.",
            "critical_failure": "Your mum announces that you are engaged to a prince. Several princes write in.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
    ],
}
