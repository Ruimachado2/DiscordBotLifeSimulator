# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_rain_shelter [llama_cult/rain_shelter.py]: borrow_their_umbrella on a win (in 2 to 8 days)
# May book:
#   then_llama_rain_shelter [llama_cult/then_llama_rain_shelter.py]: look_after_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_rain_shelter, when "borrow_their_umbrella" went well.

EVENT = {
    "id": "after_llama_rain_shelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_rain_shelter",
        "option": "borrow_their_umbrella",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Umbrella People",
    "description": "Ever since you borrowed the cult's umbrella and **actually brought it back**, they have thought of you as reliable. Now they want you to look after their gazebo for the weekend.",
    "options": [
        {
            "label": "Look after it",
            "description": "How much trouble can a gazebo be?",
            "critical_success": "It comes through a gale without a crease. They are so grateful that they insist on paying you.",
            "success": "You hand it back in one piece and receive a tin of flapjacks.",
            "mild_success": "It comes through with one bent leg, which they say gives it personality.",
            "mild_failure": "It takes off in the night. You find it two gardens away.",
            "failure": "It collapses on you while you are admiring it.",
            "critical_failure": "It sails over the rooftops and you have to buy them a new one.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Throw a tea party under it",
            "description": "A gazebo is for using.",
            "critical_success": "The whole street turns up with cake. The robes call it the finest humble gathering in memory.",
            "success": "A lovely afternoon, with tea and only one wasp.",
            "mild_success": "Three people come, and one of them brings the notes from the last meeting.",
            "mild_failure": "It rains sideways and everyone huddles round one pole.",
            "failure": "The robes arrive early, stay late and finish your biscuits.",
            "critical_failure": "The barbecue gets too close and there is now a window in the roof.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Politely decline",
            "description": "You've done enough for their things.",
            "critical_success": "They admire your honesty so much that they send round a jar of jam.",
            "success": "They understand completely and wish you a dry week.",
            "mild_success": "They understand, though their faces fall a little.",
            "mild_failure": "They leave it with you anyway, 'in case you change your mind'.",
            "failure": "You spend twenty minutes declining on the doorstep, in the rain.",
            "critical_failure": "They take it so meekly that you end up carrying it to their hall yourself.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
