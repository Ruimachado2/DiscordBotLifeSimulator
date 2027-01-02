# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_door_collection [llama_cult/after_llama_door_collection.py]: call_on_them_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_door_collection, when "call_on_them_first" went badly.

EVENT = {
    "id": "then_llama_door_collection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_door_collection",
        "option": "call_on_them_first",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Return Visit",
    "description": "Calling on the worry collectors did not go as planned. Now one of them is at your gate with a clipboard, asking **how they could have done better**.",
    "options": [
        {
            "label": "Give honest feedback",
            "description": "Tell it as it was",
            "critical_success": "They take every word to heart, stop lurking altogether and send round a jar of humble jam.",
            "success": "They note it down and thank you sincerely.",
            "mild_success": "They note half of it.",
            "mild_failure": "They want examples, and more examples.",
            "failure": "One of them cries, and you have to make tea.",
            "critical_failure": "They found a committee on your feedback and put you on it.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Give them full marks",
            "description": "Get rid of them nicely",
            "critical_success": "They're so overjoyed that they carry off all your worries free, and you float about for days.",
            "success": "They look very happy and leave.",
            "mild_success": "They go, then come back to check you meant it.",
            "mild_failure": "They ask why not eleven.",
            "failure": "They want you to say it at their meeting.",
            "critical_failure": "They print your praise on every leaflet in town.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
        },
        {
            "label": "Invite them in",
            "description": "Sort it out over biscuits",
            "critical_success": "It's the gentlest afternoon imaginable, and they leave with your worries and wash the cups.",
            "success": "A nice chat and a lighter heart.",
            "mild_success": "Pleasant enough, though they stay late.",
            "mild_failure": "They say they are not good enough for your chairs, and stand.",
            "failure": "They eat every biscuit, apologising.",
            "critical_failure": "Their friends arrive, and you buy more biscuits than you can bear.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
