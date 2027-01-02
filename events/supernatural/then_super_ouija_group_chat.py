# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_ouija_group_chat [supernatural/after_super_ouija_group_chat.py]: vote_in_the_poll on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_ouija_group_chat, when "vote_in_the_poll" went badly.

EVENT = {
    "id": "then_super_ouija_group_chat",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_ouija_group_chat",
        "option": "vote_in_the_poll",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "GH0ST_1781's Birthday",
    "description": "**GH0ST_1781's poll did not go well for you**, and it's feeling confident. It has announced, IN CAPITALS, a birthday party for itself, and named you as the organiser.",
    "options": [
        {
            "label": "Throw it properly",
            "description": "Candles for 1781?",
            "critical_success": "It's the party of the year. Everyone comes, and the ghost is so happy that it promises never to poll you again.",
            "success": "Cake, games and one very moved skull emoji.",
            "mild_success": "A small party. It says it's had worse, centuries ago.",
            "mild_failure": "It hates the music.",
            "failure": "Nobody can work out how to put a hat on it.",
            "critical_failure": "The candles set off the smoke alarm and the whole party stands in the drive blaming you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Send a virtual card",
            "description": "Cheap and cheerful",
            "critical_success": "Your card is so funny that it pins it to the chat and everyone declares you its favourite.",
            "success": "It replies with a single balloon.",
            "mild_success": "It asks why there's no present.",
            "mild_failure": "The animation freezes on the sad bit.",
            "failure": "You get the age wrong by a century.",
            "critical_failure": "You send one meant for a christening, and it starts a new poll about you.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Leave the chat",
            "description": "Happy birthday to nobody",
            "critical_success": "You mute the lot, sleep very deeply and hear later that the party was dull without you.",
            "success": "Blessed silence.",
            "mild_success": "You leave, and only peek twice.",
            "mild_failure": "You're added straight back.",
            "failure": "The ghost texts you directly.",
            "critical_failure": "It moves the party to your bedroom mirror, and writes in the steam.",
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
