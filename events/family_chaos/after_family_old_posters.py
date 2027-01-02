# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_old_posters [family_chaos/old_posters.py]: do_the_pose on a win (in 2 to 8 days)
# --- End of story links ---

# Follows family_old_posters, when "do_the_pose" went well.

EVENT = {
    "id": "after_family_old_posters",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_old_posters",
        "option": "do_the_pose",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"children": {"min": 1}, "flags": ["signed_rockstar"]},
    "title": "One More Time",
    "description": "You **did the old rock-star pose** when the posters turned up, and it went down better than you dared hope. Now word has spread, and the village hall fundraiser would like that pose on a tea towel.",
    "options": [
        {
            "label": "Pose for the tea towel",
            "description": "The trousers may need to be made bigger.",
            "critical_success": "The tea towels sell out in an hour and your share is surprisingly large.",
            "success": "A good picture, a good sale and only a little shame.",
            "mild_success": "The print is blurry, which helps everyone.",
            "mild_failure": "The photographer asks you to 'do it younger'.",
            "failure": "You hold it too long and can't stand up straight.",
            "critical_failure": "The tea towel is printed six feet wide and hung over the gate.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask the family first",
            "description": "It's their reputation too.",
            "critical_success": "They say yes, design it themselves and are clearly proud of you.",
            "success": "They agree, with a few sensible rules.",
            "mild_success": "They agree if their name is nowhere near it.",
            "mild_failure": "They say no and mean it.",
            "failure": "Everyone ends up talking about your old haircuts.",
            "critical_failure": "They've already made their own version, and it's deeply unkind.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Retire the pose",
            "description": "Legends should rest.",
            "critical_success": "Your dignified refusal becomes a story of its own, and fans send a fond gift.",
            "success": "You say no, and everyone's quietly relieved.",
            "mild_success": "You say no, but do it once more in private.",
            "mild_failure": "They use an old photo instead. A worse one.",
            "failure": "You're asked to sing in place of it.",
            "critical_failure": "Someone else does your pose, badly, under your name.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
        },
    ],
}
