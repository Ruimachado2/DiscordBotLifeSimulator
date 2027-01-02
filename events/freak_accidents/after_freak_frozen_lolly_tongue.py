# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_frozen_lolly_tongue [freak_accidents/frozen_lolly_tongue.py]: phone_a_friend on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_frozen_lolly_tongue, when "phone_a_friend" went badly.

EVENT = {
    "id": "after_freak_frozen_lolly_tongue",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_frozen_lolly_tongue",
        "option": "phone_a_friend",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Lolly Legend",
    "description": "Calling for help with your **lolly-stuck tongue** did not go quietly, and the story has got bigger every time it is told. Now the company that makes that lolly has written. They want to hear your side.",
    "options": [
        {
            "label": "Demand compensation",
            "description": "Your tongue has rights.",
            "critical_success": "They send a handsome cheque and a year's supply of ice lollies, pre-thawed.",
            "success": "They send a polite apology and a small cheque.",
            "mild_success": "They send vouchers for more lollies.",
            "mild_failure": "They point out the date on the wrapper.",
            "failure": "Their reply is mostly small print.",
            "critical_failure": "They ask you to pay for eating a museum piece.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Star in their safety advert",
            "description": "Do not lick. A warning.",
            "critical_success": "Your acting is magnificent and the fee is better still.",
            "success": "A tidy fee and a mild sort of fame.",
            "mild_success": "They only use your tongue.",
            "mild_failure": "It takes thirty takes, all with a real lolly.",
            "failure": "Everyone you know sees it, muted and on a loop.",
            "critical_failure": "You get stuck again, on camera, and that's the version they use.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Never speak of it",
            "description": "Lips sealed. Properly.",
            "critical_success": "Within a week the whole thing is forgotten, and you feel marvellous.",
            "success": "The story fizzles out.",
            "mild_success": "Only one person still brings it up.",
            "mild_failure": "Saying nothing only makes people talk more.",
            "failure": "Somebody gets you a lolly-shaped cake.",
            "critical_failure": "The local paper prints 'Mystery Tongue Refuses to Comment' with your photo.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
    ],
}
