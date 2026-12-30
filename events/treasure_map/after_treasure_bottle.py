# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   treasure_bottle [treasure_map/bottle.py]: write_back on a win (in 2 to 8 days)
# --- End of story links ---

# Follows treasure_bottle, when "write_back" went well.

EVENT = {
    "id": "after_treasure_bottle",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "treasure_bottle",
        "option": "write_back",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Bottle Gets About",
    "description": "**The reply you sent off in the pop bottle** has found readers. There are now nine bottles on your doorstep, each with a small damp problem inside and the words 'you seemed like someone who writes back'.",
    "options": [
        {
            "label": "Answer all nine",
            "description": "Get the good pen out.",
            "critical_success": "Your advice is so sound that one grateful writer encloses an old gold coin.",
            "success": "Nine replies, nine drains, nine warm feelings.",
            "mild_success": "You manage six and a kind scribble.",
            "mild_failure": "The advice gets mixed up and a man is told to prune his aunt.",
            "failure": "Your hand seizes up at number four.",
            "critical_failure": "Twenty-seven bottles come back by morning. They have follow-up questions.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Start an advice column",
            "description": "Do it properly, for a fee.",
            "critical_success": "The local paper signs you up and calls you Auntie Bottle. It pays well.",
            "success": "Your column goes down nicely and the cheque is real.",
            "mild_success": "You get a small fee and a lot of damp post.",
            "mild_failure": "The editor cuts all your best advice.",
            "failure": "You advise someone to 'just shout at it'. They do, at the editor.",
            "critical_failure": "The paper is sued by a heron, and somehow you're paying.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Take them to the recycling",
            "description": "Glass is glass.",
            "critical_success": "Under the last bottle is a note: 'Quite right, look after yourself.' There's a fiver with it.",
            "success": "Clink, clink, done. You feel light.",
            "mild_success": "You keep one. You can't help it.",
            "mild_failure": "One bottle won't go in the bin.",
            "failure": "The bin spits them back with a note attached.",
            "critical_failure": "The drains rumble all night and by morning there are fifty, all disappointed.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+XS"},
        },
    ],
}
