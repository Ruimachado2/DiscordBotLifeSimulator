# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_door_collection [llama_cult/door_collection.py]: pretend_nobody_s_in on a loss (in 2 to 8 days)
# May book:
#   then_llama_door_collection [llama_cult/then_llama_door_collection.py]: call_on_them_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows llama_door_collection, when "pretend_nobody_s_in" went badly.

EVENT = {
    "id": "after_llama_door_collection",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_door_collection",
        "option": "pretend_nobody_s_in",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Sorry We Missed You",
    "description": "Pretending to be out did not get rid of the robed worry collectors as neatly as you'd hoped. Today a card drops through the door: **'Sorry we missed you. (We didn't.)'**",
    "options": [
        {
            "label": "Call on them first",
            "description": "Get it over with.",
            "critical_success": "They're so honoured that they take every worry you have and give you tea.",
            "success": "A pleasant chat, and they promise to stop lurking.",
            "mild_success": "They're nice about it, and give you a lot of leaflets.",
            "mild_failure": "You arrive during quiet hour and have to whisper for ages.",
            "failure": "They pretend to be out. They are very good at it.",
            "critical_failure": "You get roped into holding the basket for a whole round of the street.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"critical_success": {"cult": "+2"}, "success": {"cult": "+1"}},
        },
        {
            "label": "Leave a worry on the step",
            "description": "Contactless collection.",
            "critical_success": "They take it and leave a note so kind that you read it twice.",
            "success": "Collected by teatime. You feel lighter.",
            "mild_success": "They take it, and leave half behind.",
            "mild_failure": "A gust takes your worry into the neighbour's garden.",
            "failure": "They say it isn't a real worry and leave it there.",
            "critical_failure": "Your worry is left out overnight and grows.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stick up a 'no callers' sign",
            "description": "Be clear.",
            "critical_success": "They admire the lettering so much that they respect it for ever.",
            "success": "They read it, bow to it and go.",
            "mild_success": "They obey it, but wave from the pavement.",
            "mild_failure": "They ring to ask whether they count.",
            "failure": "They add a leaflet to the sign.",
            "critical_failure": "They think the sign is a cry for help and bring the whole flock.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"cult": "-1", "neighbours": "-1"}},
        },
    ],
}
