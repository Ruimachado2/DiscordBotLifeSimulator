# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_overnight_celebrity [internet_fame/overnight_celebrity.py]: delete_every_app on a win (in 2 to 8 days)
# May book:
#   then_net_overnight_celebrity [internet_fame/then_net_overnight_celebrity.py]: take_up_birdwatching on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_overnight_celebrity, when "delete_every_app" went well.

EVENT = {
    "id": "after_net_overnight_celebrity",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_overnight_celebrity",
        "option": "delete_every_app",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "All This Spare Time",
    "description": "You turned your back on three million followers and found some quiet. It turns out you now have **whole evenings with hardly anything to scroll**, and something ought to go in them.",
    "options": [
        {
            "label": "Take up birdwatching",
            "description": "Look at things that don't look back.",
            "critical_success": "You spot a bird nobody has recorded here in years, and feel pure joy.",
            "success": "A blissful hobby. Your shoulders drop an inch.",
            "mild_success": "You see several pigeons and enjoy them all.",
            "mild_failure": "You watch a carrier bag for an hour.",
            "failure": "You lose a flask in a hedge.",
            "critical_failure": "A heron takes your sandwiches and you fall in the reeds.",
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Join a club",
            "description": "People, in a room.",
            "critical_success": "You find your people, and they haven't the faintest idea you were ever famous.",
            "success": "A friendly bunch and a standing invitation.",
            "mild_success": "Nice enough, with strong views on tea.",
            "mild_failure": "It's the wrong night and you join a tax discussion.",
            "failure": "Someone recognises your eyebrow.",
            "critical_failure": "You're elected treasurer before you've sat down.",
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Write it all down",
            "description": "Your side of the story.",
            "critical_success": "Your memoir of a very short fame is snapped up by a small publisher.",
            "success": "You write a few good chapters and feel you understand it at last.",
            "mild_success": "You manage a page and a good title.",
            "mild_failure": "You spend all evening sharpening pencils.",
            "failure": "It reads like a shopping list.",
            "critical_failure": "Your draft blows out of the window and the fuss starts again for one long day.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L"},
        },
    ],
}
