# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_home_power_cut_board_games [home_life/after_home_power_cut_board_games.py]: tell_a_brand_new_one on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_home_power_cut_board_games, when "tell_a_brand_new_one" went well.

EVENT = {
    "id": "then_home_power_cut_board_games",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_home_power_cut_board_games",
        "option": "tell_a_brand_new_one",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Ghost of the Step",
    "description": "Your new ghost story went down well enough on the doorstep. Now somebody swears **they've seen your ghost** down by the bus shelter.",
    "options": [
        {
            "label": "Go and investigate",
            "description": "Torch, coat, courage",
            "critical_success": "You find a sheet, a mop and a very grateful audience, and you walk home a local hero.",
            "success": "It's a carrier bag on a post. Everyone is relieved, and you enjoyed the walk.",
            "mild_success": "You find nothing, but it's a cold, fresh night out.",
            "mild_failure": "The torch dies and you walk into the shelter.",
            "failure": "Something hoots and you run all the way home.",
            "critical_failure": "You shriek at your own reflection in front of half the street.",
            "effects": {"happiness": "+S", "fitness": "+XS", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
        },
        {
            "label": "Add a sequel",
            "description": "Give the public what it wants",
            "critical_success": "Your second part is so good that people pass a hat round without being asked, and it comes back full of coins.",
            "success": "A fine new chapter. They beg for a third.",
            "mild_success": "It's decent, though the ghost now has a cousin.",
            "mild_failure": "You give away the ending in the first line.",
            "failure": "Your ghost gets a tax problem and the crowd drifts off.",
            "critical_failure": "You contradict the whole first story and are booed by candlelight.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Confess it's made up",
            "description": "End the ghost story for good",
            "critical_success": "They laugh with relief and crown you the best liar in the road, with cake.",
            "success": "Everyone calms down and goes home for cocoa.",
            "mild_success": "Most of them believe you.",
            "mild_failure": "They say that's just what the ghost would want you to say.",
            "failure": "The one who saw it is deeply offended.",
            "critical_failure": "Now they think you're covering up for the ghost.",
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
