# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_new_neighbour [friends/new_neighbour.py]: keep_yourself_to_yourself on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_new_neighbour, when "keep_yourself_to_yourself" went badly.

EVENT = {
    "id": "after_friend_new_neighbour",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_new_neighbour",
        "option": "keep_yourself_to_yourself",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Canoe Invitation",
    "description": "Your **polite wave** did not keep the new neighbour away. Now the neighbour with the cardboard chef is standing on your path, holding an envelope: would you like to help put their new canoe in the water?",
    "options": [
        {
            "label": "Get in the canoe",
            "description": "Just this once.",
            "critical_success": "A glorious afternoon on the river. They turn out to be wonderful, and you fish a soggy but spendable note from the water.",
            "success": "It's a lovely paddle, and they're good company.",
            "mild_success": "You go round in circles, chatting.",
            "mild_failure": "You've got the paddle with the hole.",
            "failure": "You capsize in the shallows.",
            "critical_failure": "The canoe floats off without either of you, and you walk home covered in river weed.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Explain you like quiet",
            "description": "Gently, over the fence.",
            "critical_success": "They understand completely, bake you a quiet cake and become the perfect neighbour.",
            "success": "They take it well and switch to nodding.",
            "mild_success": "They agree, and whisper their greetings.",
            "mild_failure": "They think you said 'quiet canoeing'.",
            "failure": "They're upset, and wave sadly, all day.",
            "critical_failure": "The cardboard chef is left on your step, watching you, to make you feel guilty.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Send the chef back",
            "description": "No message. Just the chef.",
            "critical_success": "They think it's a brilliant joke and leave you a hamper, then leave you be.",
            "success": "The chef returns home and so does peace.",
            "mild_success": "The chef comes back once, with a hat.",
            "mild_failure": "They take it as the start of a game.",
            "failure": "The chef blows into the road and they blame you.",
            "critical_failure": "The chef is run over by a van, and you're replacing him.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
