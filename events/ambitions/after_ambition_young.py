# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ambition_young [ambitions/young.py]: weird on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ambition_young, when "weird" went well.

EVENT = {
    "id": "after_ambition_young",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ambition_young",
        "option": "weird",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Somebody's Noticed You Looking",
    "description": "You've started looking into the strange things in this town, and it has gone rather well. This morning there's an envelope under your door: **'We see you're interested. Please stop, or come to tea.'**",
    "options": [
        {
            "label": "Go to tea",
            "description": "Bring your notebook and an open mind.",
            "critical_success": "Three very old people, excellent scones and one answer to a question you hadn't asked yet. You leave very excited.",
            "success": "Nobody explains anything, but they're delightful and you take home cake.",
            "mild_success": "Good tea, and they only talk about hedges.",
            "mild_failure": "They ask all the questions, and write down your answers.",
            "failure": "The chairs are facing the wall. So is your host.",
            "critical_failure": "You blink and it's next morning, and you're holding a teapot you can't put down.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
        },
        {
            "label": "Stake out your own door",
            "description": "See who delivers the next one.",
            "critical_success": "You catch them in the act: a hedgehog with a tiny bag. It's the best thing you've ever seen.",
            "success": "You see a shape and a scarf, and get it all in your notebook.",
            "mild_success": "You doze, but there's a footprint in the morning.",
            "mild_failure": "You watch the door. They use the window.",
            "failure": "You wake with a blanket round you and a note saying you looked cold.",
            "critical_failure": "You tackle the postie, who's only bringing the gas bill.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"health": 1},
        },
        {
            "label": "Reply: 'No thank you'",
            "description": "You'll carry on looking, though.",
            "critical_success": "They write back that they admire your nerve, and enclose a map with one helpful cross.",
            "success": "Nothing more comes. You feel bold and very pleased with yourself.",
            "mild_success": "A second envelope arrives. It's empty, which is something.",
            "mild_failure": "They reply in red ink, about manners.",
            "failure": "Your reply comes back marked 'Not Known At This Reality'.",
            "critical_failure": "Every clock you own now tuts.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
