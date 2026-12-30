# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   conduct_shifty_consultant [conduct/shifty_expert.py]: pretend_to_be_your_own_lodger on a win (in 2 to 8 days)
# --- End of story links ---

# Follows conduct_shifty_consultant, when "pretend_to_be_your_own_lodger" went well.

EVENT = {
    "id": "after_conduct_shifty_consultant",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "conduct_shifty_consultant",
        "option": "pretend_to_be_your_own_lodger",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["known_shifty"]},
    "title": "Post for the Lodger",
    "description": "Your performance as your own lodger impressed the whole back-door queue. Now **the lodger has post**: a job offer, a love letter and a postal vote.",
    "options": [
        {
            "label": "Take the lodger's job",
            "description": "It's only a few hours.",
            "critical_success": "The lodger is a triumph at work and gets a bonus, which fits your pocket perfectly.",
            "success": "A short, well-paid bit of work under an excellent moustache.",
            "mild_success": "The pay's small and the moustache itches.",
            "mild_failure": "They want references from the lodger's last lodger.",
            "failure": "You forget which limp you had.",
            "critical_failure": "The moustache catches in a machine, and you're billed for the machine.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Retire the lodger",
            "description": "He's moving abroad. Very suddenly.",
            "critical_success": "The farewell do is so well attended that the collection comes to a tidy sum, and you take it gracefully on his behalf.",
            "success": "He leaves, you wave, and you're only one person again.",
            "mild_success": "They believe he's gone, apart from the lollipop lady.",
            "mild_failure": "They want a forwarding address.",
            "failure": "He's seen at the chip shop that evening.",
            "critical_failure": "They report him missing and Inspector Dimmock moves in to wait.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Own up to the queue",
            "description": "It was you all along.",
            "critical_success": "They cheer. They knew, they say, and they've never had better entertainment. Drinks are on them.",
            "success": "They take it well and ask for excuses from the real you.",
            "mild_success": "They're a bit hurt. They liked him.",
            "mild_failure": "They say you're lying, and ask to speak to him.",
            "failure": "They feel such fools that they stop saying hello.",
            "critical_failure": "They tell you everything they told him about you, again.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "honest",
        },
    ],
}
