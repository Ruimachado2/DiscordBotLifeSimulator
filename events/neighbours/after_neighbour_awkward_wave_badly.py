# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_awkward_wave [neighbours/awkward_wave.py]: cross_the_road_and_chat on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_awkward_wave, when "cross_the_road_and_chat" went badly.

EVENT = {
    "id": "after_neighbour_awkward_wave_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_awkward_wave",
        "option": "cross_the_road_and_chat",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Same Time Tomorrow",
    "description": "**Crossing the road to chat** left you both feeling very awkward. This morning you step outside to see the very same neighbour closing their door at the very same moment.",
    "options": [
        {
            "label": "Try the chat again",
            "description": "You've rehearsed",
            "critical_success": "You're relaxed, funny and word perfect. By the bus stop you've made a real friend.",
            "success": "An easy chat about nothing much. Waving at each other feels normal now.",
            "mild_success": "It goes fine until you both say goodbye and then keep walking together.",
            "mild_failure": "You open with the weather and never leave it.",
            "failure": "Your rehearsed line comes out backwards.",
            "critical_failure": "You bring up last time, in detail, and they miss the bus to escape.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-XS", "stress": 20},
        },
        {
            "label": "Pretend to take a call",
            "description": "The oldest way to hide",
            "critical_success": "You act it so well that they give you a kind nod and all the awkwardness goes away.",
            "success": "They wave, you point at the phone, everyone's relieved.",
            "mild_success": "It works, though you say 'bye' to nobody too loudly.",
            "mild_failure": "Your phone rings while you're talking into it.",
            "failure": "You're holding it upside down.",
            "critical_failure": "You're holding a banana. They've seen. So has the bus queue.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Take the long way",
            "description": "A brisk detour",
            "critical_success": "The detour is glorious: blackbirds, fresh bread and a much earlier bus.",
            "success": "A pleasant walk, and nobody has to say anything.",
            "mild_success": "You arrive at the next stop to find they've had the same idea.",
            "mild_failure": "You jog for the bus and arrive purple.",
            "failure": "You meet them coming the other way, halfway.",
            "critical_failure": "You're caught creeping through a hedge to avoid them.",
            "effects": {"fitness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
        },
    ],
}
