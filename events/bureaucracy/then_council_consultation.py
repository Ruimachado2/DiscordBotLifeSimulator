# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_consultation [bureaucracy/after_council_consultation.py]: switch_to_the_leek on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_consultation, when "switch_to_the_leek" went well.

EVENT = {
    "id": "then_council_consultation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_consultation",
        "option": "switch_to_the_leek",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Planting Day",
    "description": "In the big argument about the roundabout, you **joined the side that wants leeks**, and they welcomed you. Now it's planting day, and they'd like you to plant the first one.",
    "options": [
        {
            "label": "Plant it with ceremony",
            "description": "Full speech, then the trowel.",
            "critical_success": "It goes in perfectly straight while a brass band plays. It's the finest leek the roundabout has ever seen.",
            "success": "A tidy planting and a happy crowd.",
            "mild_success": "It leans a bit. So do leeks, you're told.",
            "mild_failure": "You plant it roots up.",
            "failure": "The trowel bends and the band finishes without you.",
            "critical_failure": "You step backwards into the traffic cones and take the leek with you.",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Guard it overnight",
            "description": "The teapot people may attack.",
            "critical_success": "You chase off a raid by people armed with lids, and in the morning the leek is unharmed. They make you Keeper of the Leek.",
            "success": "A quiet, starry night. The leek is safe.",
            "mild_success": "You doze, but nothing happens.",
            "mild_failure": "A snail gets past you.",
            "failure": "It rains for eight hours.",
            "critical_failure": "You wake to find you've rolled onto it.",
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"health": 1},
        },
        {
            "label": "Offer a corner to gravel",
            "description": "Let both sides have something.",
            "critical_success": "A leek in a ring of gravel. Both sides weep at the beauty of it and nobody argues again.",
            "success": "Both camps accept it, and shake your hand.",
            "mild_success": "A very small corner is agreed.",
            "mild_failure": "Each side thinks you've let them down.",
            "failure": "The man from the town hall says there's no form for that.",
            "critical_failure": "Gravel is thrown. Leeks are waved. People are shouting your name.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
    ],
}
