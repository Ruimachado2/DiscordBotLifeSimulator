# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   tech_locker_night_off [gadgets/locker_night_off.py]: sweet_talk_the_locker on a big win (in 2 to 7 days)
# --- End of story links ---

# Locker Fourteen Says No

EVENT = {
    "id": "tech_parcel_locker",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Locker Fourteen Says No",
    "description": (
        "Your parcel is behind a little metal door. The parcel locker, who talks like a nightclub doorman, says not tonight."
    ),
    "options": [
        {
            "label": "Show your code again",
            "description": "Calmly. Screen brightness up.",
            "critical_success": "It takes one look, calls you a regular and opens every door at once. Yours has a free gift in it.",
            "success": "It studies the code, then steps aside. Enjoy your parcel.",
            "mild_success": "It opens a crack and you fish the parcel out.",
            "mild_failure": "It says that code is for a different you.",
            "failure": "It opens locker fifteen, which contains one wet shoe.",
            "critical_failure": "It returns your parcel to the depot, at your expense.",
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"rep": {"appliances": {"min": 4}}},
                    "success": "'Why didn't you say? You're a friend of the family.' It steps aside before the code's even up.",
                    "mild_failure": "It says it'd love to, you being such a friend to appliances, but rules are rules.",
                },
            ],
        },
        {
            "label": "Say nice things to the locker",
            "key": "sweet_talk_the_locker",
            "description": "Tell it its doors look lovely.",
            "critical_success": "Nobody's ever been nice to it. It opens up, in both senses, and you're on the list for life.",
            "success": "It softens. Go on then, it says, just this once.",
            "mild_success": "It lets you in with a warning about your trainers.",
            "mild_failure": "It's heard that one before.",
            "failure": "It tells the queue you tried to trick it.",
            "critical_failure": "It bars you. From a locker.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+M", "happiness": "+M"},
            "sets": {"rep": {"appliances": "+1"}},
        },
        {
            "label": "Force it open",
            "key": "prise_it_open",
            "description": "It's only a little door.",
            "conditions": {"fitness": {"min": 60}},
            "critical_success": "The door pops, the locker is deeply impressed and offers you work on the other doors, which you nobly refuse.",
            "success": "Off it comes. You leave with your parcel and a respectful silence.",
            "mild_success": "You get the parcel, slightly bent.",
            "mild_failure": "You bend your own key and nothing else.",
            "failure": "The locker shrieks for security, and security is a large man called Phil.",
            "critical_failure": "The door comes off and you're sent an invoice for a whole new locker.",
            "money_lost": {"critical_failure": -150},
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Come back tomorrow",
            "description": "There's a different shift.",
            "critical_success": "The day locker is a sweetheart. It hands over your parcel and someone's unclaimed voucher.",
            "success": "In daylight it's a different machine. Collected.",
            "mild_success": "Collected, after a short lecture.",
            "mild_failure": "The same locker is doing a double shift.",
            "failure": "The parcel has been sent back to the depot.",
            "critical_failure": "The parcel has been sent to a depot that nobody at the company has heard of.",
            "money_gained": {"critical_success": "+S"},
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
        },
        {
            "label": "Listen to the lock",
            "description": "You have certain skills now.",
            "critical_success": "It clicks open so sweetly that the locker asks you to do it again, for the pleasure.",
            "success": "Click, click, parcel. The locker pretends it opened the door itself.",
            "mild_success": "It opens, eventually, with a lot of tutting.",
            "mild_failure": "It hums loudly so you can't hear the lock click.",
            "failure": "Wrong locker. You have a stranger's slippers to put back.",
            "critical_failure": "Security Phil recognises the technique and you're billed for a new lock.",
            "money_lost": {"critical_failure": "-S"},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conditions": {"flags": ["heist_safecracker"]},
        },
    ],
}
