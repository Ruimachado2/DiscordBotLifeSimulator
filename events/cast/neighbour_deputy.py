# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_neighbour_telescope [cast/neighbour_telescope.py]: keep_a_faithful_log on a win (in 6 to 14 days)
# --- End of story links ---

# Keeping a good log gets the character promoted.

EVENT = {
    "id": "cast_neighbour_deputy",
    "faction": "neighbours",
    "title": "Deputy Watcher",
    "description": "{neighbour} has read your notes from the day with the telescope. Twice. They are on your doorstep holding a small badge made from a bottle top, and they look very serious. 'We need a helper,' they say, 'a deputy watcher.'",
    "once": True,
    "conditions": {"cast": {"neighbour": {"min": 1}}},
    "after": {
        "event": "cast_neighbour_telescope",
        "option": "keep_a_faithful_log",
        "outcome": "win",
        "in_days": [6, 14],
    },
    "options": [
        {
            "label": "Accept the badge",
            "description": "Pin it on with pride.",
            "critical_success": "On your first shift you spot a lost tortoise and reunite it with a family who cry. The street talks of little else.",
            "success": "You make your promise on a copy of the bin day calendar. People start waving.",
            "mild_success": "You do one shift, mostly about a cat.",
            "mild_failure": "You report yourself by mistake.",
            "failure": "You watch the wrong street all evening.",
            "critical_failure": "The pin goes into your finger and the oath comes out rather differently.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "sets": {"cast": {"neighbour": "+2"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Ask who watches the watchers",
            "description": "It seems a fair question.",
            "critical_success": "{neighbour} is silent for a long time, then hands you a second, smaller badge. 'You do,' they say, and looks relieved.",
            "success": "{neighbour} admits nobody does, and would quite like somebody to.",
            "mild_success": "They say it's in another notebook.",
            "mild_failure": "They point upwards and change the subject.",
            "failure": "They write your question down under 'Concerns'.",
            "critical_failure": "There is a woman at the end of the road with a bigger telescope. She has been taking notes this whole time.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Politely decline",
            "description": "You like your evenings.",
            "critical_success": "{neighbour} respects this enormously and takes you off the list of people to watch.",
            "success": "They nod and put the badge away for someone worthy.",
            "mild_success": "They leave it on the step in case.",
            "mild_failure": "They ask what you're doing with your evenings instead, and write it down.",
            "failure": "The next newsletter has a column about commitment.",
            "critical_failure": "You are now watched twice as hard.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
    ],
}
