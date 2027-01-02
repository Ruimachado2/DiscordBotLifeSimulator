# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_out_of_office_reply [work/after_work_out_of_office_reply.py]: blame_the_it_department on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Out of Office Reply

EVENT = {
    "id": "work_out_of_office_reply",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Out of Office Reply",
    "description": (
        "You set up your automatic out-of-office message before a long weekend, and wrote it in a hurry. "
        "On Tuesday you learn that it said, to everyone who emailed, 'I am away and fully intend to stay away'.\n\n"
        "It also, somehow, included a small picture of a beach."
    ),
    "options": [
        {
            "label": "Send a cheerful clarification",
            "description": "Laugh it off, with a smiley.",
            "critical_success": "Everyone laughs, the boss says it was 'the most honest thing in the building' and a rumour of a pay rise follows.",
            "success": "The joke lands, and several people say they wish they had written it.",
            "mild_success": "Most people laugh, though one person replies 'noted' and nothing else.",
            "mild_failure": "The clarification goes out with the beach picture still attached.",
            "failure": "The cheerful email is also an auto-reply, so you get stuck in a loop with the building's own system.",
            "critical_failure": "The smiley is misread as sarcasm and the boss asks to see you at four.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Say you meant it",
            "key": "own_it",
            "description": "Say you meant every word.",
            "critical_success": "The office is amazed, and you become a minor legend. People ask how to be as brave.",
            "success": "A few people give you a quiet thumbs up, and nobody dares to mention it again.",
            "mild_success": "It is awkward, and also kind of brilliant. People may trust you a bit less now.",
            "mild_failure": "A manager calls it 'a bold choice', which is not a compliment.",
            "failure": "HR sends a gentle email called 'a quick chat'.",
            "critical_failure": "HR sends a long email called 'a not-so-quick chat', with a slide deck.",
            "checks": {"social": 1, "stress": 1},
            "effects": {"stress": "+S", "happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_reply_all",
                            },
                        ],
                        "not_happened": [
                            {"event": "work_reply_all", "option": "double_down", "outcome": "loss"}
                        ],
                    },
                    "success": "After the tangerine business, people expect this sort of thing from you. A few quiet thumbs up.",
                    "mild_success": "Somebody says 'at least it wasn't to the radio station this time'.",
                    "failure": "HR sends a gentle email called 'another quick chat', with a small fruit attached.",
                },
            ],
        },
        {
            "label": "Quietly change it and say nothing",
            "description": "Fix it and hope nobody noticed.",
            "critical_success": "Nobody saw it at all, and your inbox is calm for the first time in months.",
            "success": "The new message is dull and perfect, and the matter is soon forgotten.",
            "mild_success": "A few people mention it but fall silent when they see you.",
            "mild_failure": "The new message accidentally says 'out of the office' in a different way.",
            "failure": "You fix the message but forget to take down the beach picture.",
            "critical_failure": "The old message comes back every night, like a ghost, for a week.",
            "checks": {"intelligence": 1, "stress": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Blame the IT department",
            "conduct": "shifty",
            "description": "It is always the system's fault.",
            "critical_success": "IT agrees, says 'known issue', and a small cheer goes up in the office.",
            "success": "IT shrugs and says it could be true, and people stop blaming you.",
            "mild_success": "The excuse half works, though IT looks at you with a long, tired stare.",
            "mild_failure": "IT checks the logs and the logs say you typed it.",
            "failure": "IT shows the whole office the logs, with the timestamps.",
            "critical_failure": "IT has a screenshot, and it is put on a slide at the quarterly meeting.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
