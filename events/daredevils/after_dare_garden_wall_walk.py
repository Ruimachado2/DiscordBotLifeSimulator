# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_garden_wall_walk [daredevils/garden_wall_walk.py]: take_it_slowly_one_wall_at_a_time on a win (in 2 to 8 days)
# --- End of story links ---

# Follows dare_garden_wall_walk, when "take_it_slowly_one_wall_at_a_time" went well.

EVENT = {
    "id": "after_dare_garden_wall_walk",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_garden_wall_walk",
        "option": "take_it_slowly_one_wall_at_a_time",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Slow Championships",
    "description": "You took the garden walls slowly and made it all the way to the end. A man with a very long beard has been in touch: **you've been entered in the Slow Championships**, and you're one of the favourites.",
    "options": [
        {
            "label": "Slow bicycle race",
            "description": "Last over the line wins.",
            "critical_success": "You take nine minutes to go ten feet, without touching down once, and collect the prize money.",
            "success": "A magnificent crawl. You come first by coming last.",
            "mild_success": "You wobble into a respectable third.",
            "mild_failure": "You're disqualified for briefly speeding.",
            "failure": "You fall off at no miles an hour, which still hurts.",
            "critical_failure": "Your bike rolls backwards into the tea tent, and the urn is yours to replace.",
            "effects": {"money": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": -15},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Slow eating of a bun",
            "description": "Endurance of the finest sort.",
            "critical_success": "One currant at a time, you outlast a retired vicar and win a year's buns.",
            "success": "You make it last all afternoon and love every crumb.",
            "mild_success": "You're doing well until the icing.",
            "mild_failure": "A wasp speeds things up.",
            "failure": "You swallow it whole out of nerves.",
            "critical_failure": "A goose takes the bun, and the rules say that counts as eating it.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
        },
        {
            "label": "Sit and judge it",
            "description": "Someone has to watch very carefully.",
            "critical_success": "You're the only judge to stay awake, and you're paid in full plus a bonus for patience.",
            "success": "A restful day and a small fee.",
            "mild_success": "You nod off once. Nothing happened.",
            "mild_failure": "You rush a result and are shamed for rushing.",
            "failure": "Two snails dispute your ruling.",
            "critical_failure": "You sleep through the only exciting moment in forty years.",
            "effects": {"stress": "-L", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
    ],
}
