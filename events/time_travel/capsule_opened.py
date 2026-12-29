# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   y1987_time_capsule [year_1987/time_capsule.py]: any option (in 5 to 12 days)
# --- End of story links ---

# The capsule from y1987_time_capsule comes up again.

EVENT = {
    "id": "time_capsule_opened",
    "title": "The Capsule Is Opened",
    "once": True,
    "conditions": {"flags": ["escaped_1987"]},
    "after": [
        {
            "event": "y1987_time_capsule",
            "option": "put_in_a_letter_to_yourself",
            "outcome": "any",
            "in_days": [5, 12],
        },
        {
            "event": "y1987_time_capsule",
            "option": "put_in_your_phone",
            "outcome": "any",
            "in_days": [5, 12],
        },
        {
            "event": "y1987_time_capsule",
            "option": "leave_it_to_the_goose",
            "outcome": "any",
            "in_days": [5, 12],
        },
    ],
    "description": "The whole town is on the green. The council has dug up the 1987 time capsule, and Mayor {mayor} is reading out the contents. A cassette. A signed photograph.\n\nThen he stops, looks into the tin and looks, for some reason, straight at you.",
    "options": [
        {
            "label": "Step up and look",
            "description": "You know roughly what's in there.",
            "critical_success": "It's all just as you left it, and the crowd loves every word of your explanation. Mayor {mayor} gives you the photograph.",
            "success": "You help lift things out. It's strange and rather lovely to see them old.",
            "mild_success": "It's damp in there, but you can make most of it out.",
            "mild_failure": "Whatever it was, a mole has been at it.",
            "failure": "You say 'oh, there it is' before anyone's told you what it is.",
            "critical_failure": "You reach in and pull out something still ticking. It's only a clock. By then everyone is behind the bandstand.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "y1987_time_capsule", "option": "put_in_a_letter_to_yourself"}
                        ]
                    },
                    "success": "It's your letter. You read it by the bandstand, twice. You were right about nearly everything, and kind about the rest.",
                    "failure": "It's your letter. Mayor {mayor} reads it out in full, including the bit about the rash.",
                },
                {
                    "conditions": {
                        "happened": [{"event": "y1987_time_capsule", "option": "put_in_your_phone"}]
                    },
                    "success": "It's your phone. It still has one per cent, and a photo of Mayor {mayor}'s nostrils from 1987. The town talks about it for weeks.",
                    "failure": "It's your phone. It has 14,000 missed calls, and starts going through them out loud.",
                },
                {
                    "conditions": {
                        "happened": [
                            {"event": "y1987_time_capsule", "option": "leave_it_to_the_goose"}
                        ]
                    },
                    "success": "A goose steps forward, looks at what's in the tin and nods. It has been waiting. You've no idea for what, but it seems content.",
                    "failure": "There's nothing in the tin but goose down and a list of names. Yours is on it.",
                },
            ],
        },
        {
            "label": "Suggest burying a new one",
            "description": "Somebody has to think of the future.",
            "critical_success": "The town fills a second capsule by teatime, and you're asked to say a few words over it. The council loves it.",
            "success": "Mayor {mayor} is delighted. You choose the peas.",
            "mild_success": "It's agreed in principle, and sent to a committee.",
            "mild_failure": "Everyone brings something, and it's all leaflets.",
            "failure": "They bury it on top of the cricket pitch.",
            "critical_failure": "They dig straight through a water main. It's a lovely fountain, for a while.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "critical_success": {"council": "+2"},
                "success": {"council": "+1"},
                "critical_failure": {"council": "-1"},
            },
        },
        {
            "label": "Slip away behind the bandstand",
            "description": "You were never here. Or there.",
            "critical_success": "You vanish so neatly that people later argue about whether you'd come at all. You find a five-pound note back there.",
            "success": "You're home with a cup of tea before the peas come out.",
            "mild_success": "One child sees you go, and respects it.",
            "mild_failure": "A goose is behind the bandstand already. It shakes its head.",
            "failure": "You trip over the bunting and take the whole green with you.",
            "critical_failure": "You reverse into the brass band. All of it.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
