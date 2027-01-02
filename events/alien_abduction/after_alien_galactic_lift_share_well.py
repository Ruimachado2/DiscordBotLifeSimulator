# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_galactic_lift_share [alien_abduction/galactic_lift_share.py]: offer_to_navigate on a win (in 2 to 8 days)
# --- End of story links ---

# Follows alien_galactic_lift_share, when "offer_to_navigate" went well.

EVENT = {
    "id": "after_alien_galactic_lift_share_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_galactic_lift_share",
        "option": "offer_to_navigate",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Route Planner",
    "description": "Your directions got you home in that dark red saucer, and the driver hasn't forgotten. A postcard with three moons on it says: **'Planning a trip. Need someone to find the way. Just on paper.'**",
    "options": [
        {
            "label": "Draw them a map",
            "description": "Crayons and a tea towel",
            "critical_success": "Your tea towel map is a triumph. A parcel arrives with a fat fee and a jar of comet sherbet.",
            "success": "They reach the right moon and send a cheerful payment.",
            "mild_success": "They arrive by a scenic route and send half a jar of something fizzy.",
            "mild_failure": "They write to say the sizes on your map are 'unusual'.",
            "failure": "They end up back at your bus stop, twice.",
            "critical_failure": "They follow a gravy stain as if it were a road through the stars, and make you pay for the fuel.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ask to go along",
            "description": "In person or not at all",
            "critical_success": "You see a comet close enough to toast bread on, and you're home for supper.",
            "success": "A grand afternoon out past the moon. You get a window seat.",
            "mild_success": "It's mostly traffic, but one view is lovely.",
            "mild_failure": "You're travel sick somewhere near a big orange planet.",
            "failure": "You spend the whole trip folding and unfolding the map.",
            "critical_failure": "The driver drops you at the wrong end of the county and you walk home.",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"health": "-S", "stress": 15},
        },
        {
            "label": "Recommend the bus",
            "description": "It's cheaper on fuel",
            "critical_success": "The driver tries the number 6 and loves it so much that they send you a book of free passes.",
            "success": "They take your advice and seem content.",
            "mild_success": "They try the bus and complain only a little.",
            "mild_failure": "They write to ask where the bus is. Nobody knows.",
            "failure": "They park the saucer in the bus lane and give your name.",
            "critical_failure": "The bus company sends you a bill for a saucer-shaped dent.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
    ],
}
