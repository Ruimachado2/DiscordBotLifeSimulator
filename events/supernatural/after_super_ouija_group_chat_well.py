# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_ouija_group_chat [supernatural/ouija_group_chat.py]: burn_the_ouija_board on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_ouija_group_chat, when "burn_the_ouija_board" went well.

EVENT = {
    "id": "after_super_ouija_group_chat_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_ouija_group_chat",
        "option": "burn_the_ouija_board",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Too Quiet in the Chat",
    "description": "Since you burned the Ouija board and GH0ST_1781 left, **the group chat has gone very quiet**. It turns out the ghost was doing most of the talking.\n\nSomeone suggests making another board out of a pizza box.",
    "options": [
        {
            "label": "Say no to the pizza box",
            "key": "veto_the_pizza_box",
            "description": "Absolutely not.",
            "critical_success": "Everyone agrees, and you plan a real night out instead. It's the best one you've had all year.",
            "success": "Common sense wins, and someone posts a dog in a hat.",
            "mild_success": "They drop it, grumbling.",
            "mild_failure": "You're voted the boring one.",
            "failure": "They make it anyway, without you.",
            "critical_failure": "You're removed from the chat for a whole day by your own friends.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Revive the chat yourself",
            "description": "Post something brilliant.",
            "critical_success": "Your biscuit quiz of 1781 takes off, and the chat has never been livelier.",
            "success": "A good long evening of nonsense. Everyone's back.",
            "mild_success": "Two replies and a thumbs up.",
            "mild_failure": "One person reacts with a skull, and everyone goes silent.",
            "failure": "You send a message meant for one friend to all of them.",
            "critical_failure": "Your joke is screenshotted and reaches people who don't even like you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Leave the ghost a biscuit",
            "description": "A small peace offering.",
            "critical_success": "The biscuit is gone by morning, and under the plate is a very old coin, with no hard feelings.",
            "success": "It vanishes. You feel you are even now.",
            "mild_success": "It's still there, but turned over.",
            "mild_failure": "You stay up watching it and nothing happens.",
            "failure": "Your phone types BOURBON? in capitals, by itself, during a lesson or a meeting.",
            "critical_failure": "You use a stale one. Your screen shows a skull every night for a week.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
