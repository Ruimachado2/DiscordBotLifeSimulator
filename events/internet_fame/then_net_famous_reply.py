# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_famous_reply [internet_fame/after_net_famous_reply.py]: explain_it_properly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_famous_reply, when "explain_it_properly" went well.

EVENT = {
    "id": "then_net_famous_reply",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_famous_reply",
        "option": "explain_it_properly",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Kettle Correspondent",
    "description": "You explained the kettle remark on the radio and did it quite well. The station would now like you to **review other songs using household objects**.",
    "options": [
        {
            "label": "Take the slot",
            "description": "Bring your own toaster",
            "critical_success": "Your toaster review is so sharp that they pay you handsomely and give you a jingle.",
            "success": "A lively segment and a modest fee.",
            "mild_success": "It goes fine, though the whisk is hard to hear.",
            "mild_failure": "You review a song with a sponge. Nobody can tell.",
            "failure": "The blender drowns out the whole show.",
            "critical_failure": "The iron scorches the studio desk and they send you the bill.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Bring Dazzle's song back",
            "description": "Review it kindly this time",
            "critical_success": "Your review is so warm that Dazzle's fans make you an honorary one, with a badge.",
            "success": "A very kind piece, and nobody is angry with you any more.",
            "mild_success": "Most of the fans are satisfied.",
            "mild_failure": "You praise the kettle more than the song.",
            "failure": "The fans notice you yawn.",
            "critical_failure": "You sing along so badly that the old argument starts all over again.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Stick to one remark",
            "description": "Stop while you're doing well",
            "critical_success": "They say you have real style and send a hamper to mark your retirement.",
            "success": "You stop there and nobody makes you say 'kettle' again.",
            "mild_success": "You leave, though they still ring on Fridays.",
            "mild_failure": "They replay your old clip to fill the gap.",
            "failure": "A rival takes the slot and mocks your kettle.",
            "critical_failure": "They announce you've quit in tears, with violins.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
