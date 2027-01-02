# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wx_freezer_window [weather/freezer_window.py]: keep on a win (in 3 days)
# --- End of story links ---

# Hail Like Scotch Eggs

EVENT = {
    "id": "wx_big_hailstone",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Hail Like Scotch Eggs",
    "description": "The sky is throwing hailstones the size of Scotch eggs. One has landed at your feet, perfectly round, with what might be a tiny window in it.",
    "options": [
        {
            "label": "Rescue it for the freezer",
            "description": "Someone should look into this.",
            "critical_success": "You get it home frozen solid and the local paper pays handsomely for a photograph.",
            "success": "It's safely in the freezer, between the peas and a lolly.",
            "mild_success": "It's in the freezer, a bit smaller than it was.",
            "mild_failure": "It melts in your pocket, leaving a damp patch and a mystery.",
            "failure": "You slip on its friends on the way in.",
            "critical_failure": "You're hit on the head by a much larger one, clearly from the same family.",
            "key": "keep",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "deadly": "Flattened by a hailstone shaped exactly like a teapot",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wx_freezer_thaw"}]},
                    "success": "You check for a tiny window first, then put it gently between the peas and "
                    "a lolly. You know the drill.",
                    "mild_failure": "It melts in your pocket. You very much hope nobody was in.",
                }
            ],
        },
        {
            "label": "Shelter and wait",
            "description": "It's only weather.",
            "critical_success": "You share a doorway with a retired weatherman who teaches you everything, with diagrams.",
            "success": "You wait it out with a warm bun from the shop behind you.",
            "mild_success": "You wait for ages and only get hit a little.",
            "mild_failure": "The cloth roof over the doorway falls down.",
            "failure": "You shelter under a tree that collects hail and drops it all at once.",
            "critical_failure": "The doorway belongs to a shop that's closing, and you're shut in among the mops.",
            "difficulty": "easy",
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
        },
        {
            "label": "Run home with a colander on",
            "description": "Fashion is for dry days.",
            "critical_success": "You ring like a bell the whole way and arrive unmarked, to cheers from every window.",
            "success": "The colander holds. You feel like a knight.",
            "mild_success": "You make it, with a pattern of dots.",
            "mild_failure": "The colander slips over your eyes.",
            "failure": "Every hailstone finds a hole.",
            "critical_failure": "You run clanging into a parked bicycle stall. The damages are considerable.",
            "checks": {
                "fitness": 1,
                "stress": -1,
            },
            "effects": {
                "happiness": "+M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "social": "-S",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
    ],
}
