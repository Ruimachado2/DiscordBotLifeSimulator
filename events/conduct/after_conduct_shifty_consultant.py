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
    "description": "The whole queue at the back door was impressed when you pretended to be your own lodger. Now **the lodger has post**: a job offer, a love letter and a voting paper.",
    "options": [
        {
            "label": "Take the lodger's job",
            "description": "It's only a few hours.",
            "critical_success": "The lodger is a triumph at work and gets a bonus, which fits your pocket perfectly.",
            "success": "A short, well-paid bit of work under an excellent moustache.",
            "mild_success": "The pay's small and the moustache itches.",
            "mild_failure": "They want a note from the lodger's last landlord.",
            "failure": "You forget which leg had the fake limp.",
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
            "critical_success": "So many people come to the goodbye party that they collect a nice sum of money, and you politely accept it for him.",
            "success": "He leaves, you wave, and you're only one person again.",
            "mild_success": "They believe he's gone, except the lady who helps children cross the road.",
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
            "success": "They take it well and now ask the real you for excuses.",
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
