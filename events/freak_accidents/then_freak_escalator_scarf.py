# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_escalator_scarf [freak_accidents/after_freak_escalator_scarf.py]: pose_for_the_poster on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_escalator_scarf, when "pose_for_the_poster" went well.

EVENT = {
    "id": "then_freak_escalator_scarf",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_escalator_scarf",
        "option": "pose_for_the_poster",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Recognised",
    "description": "Your **safety poster face** is now part of the shopping centre. Today a small child stops dead, points at you and shouts, 'It's them! The scarf one!' Heads turn all over the food court.",
    "options": [
        {
            "label": "Do the face",
            "description": "Give the public what it wants.",
            "critical_success": "The whole food court applauds and a man looking for new stars presses some money and his card into your hand.",
            "success": "A cheer goes up. You feel properly famous.",
            "mild_success": "They laugh, although one says it's better on the poster.",
            "mild_failure": "You can't quite find the face and pull a different one.",
            "failure": "The child is frightened and cries.",
            "critical_failure": "You step back for effect, into a tray of three milkshakes, and pay for them all.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Give a safety talk",
            "description": "Use your fame for good.",
            "critical_success": "You speak so well that the manager hires you for the afternoon, scarf included.",
            "success": "A short, sensible talk. Several people tuck in their scarves.",
            "mild_success": "Two listen. It counts.",
            "mild_failure": "Your audience drifts off towards the pretzels.",
            "failure": "You demonstrate on the escalator and get your own lace caught.",
            "critical_failure": "Your warnings are so vivid that nobody will use the escalator and the shops complain.",
            "effects": {"intelligence": "+S", "social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Say it's somebody else",
            "description": "Deny your own face.",
            "critical_success": "You deny it so smoothly that the child apologises and shares a bag of chocolate buttons.",
            "success": "They shrug and lose interest. Freedom.",
            "mild_success": "Most believe you. The child does not.",
            "mild_failure": "You are standing directly under the poster as you say it.",
            "failure": "The child fetches a grown-up to compare.",
            "critical_failure": "You flee up the down escalator while the whole food court watches.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
    ],
}
