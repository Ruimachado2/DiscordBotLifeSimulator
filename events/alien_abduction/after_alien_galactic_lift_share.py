# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_galactic_lift_share [alien_abduction/galactic_lift_share.py]: offer_to_navigate on a loss (in 2 to 8 days)
# May book:
#   then_alien_galactic_lift_share [alien_abduction/then_alien_galactic_lift_share.py]: post_them_a_proper_map on a win (in 2 to 8 days)
# --- End of story links ---

# Follows alien_galactic_lift_share, when "offer_to_navigate" went badly.

EVENT = {
    "id": "after_alien_galactic_lift_share",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "alien_galactic_lift_share",
        "option": "offer_to_navigate",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Lost in the Stars",
    "description": "You tried to show the way to the driver of that little dark red saucer, and it went badly. This morning a postcard arrives from the driver: they are still lost, and would you mind telling them the way again?",
    "options": [
        {
            "label": "Talk them home",
            "description": "With a torch and a book of road maps",
            "critical_success": "You flash directions so clearly that they sail home and drop a bag of glowing mints down your chimney.",
            "success": "A grateful blink from the sky tells you they've made it.",
            "mild_success": "They get home, by way of a few wrong moons.",
            "mild_failure": "You send them to Saturn. Again.",
            "failure": "They follow your torch and land on the shed roof for the night.",
            "critical_failure": "They follow your directions into your washing line and want the damage discussed at length.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Post them a proper map",
            "description": "Buy a good one and mark the way",
            "critical_success": "The map is such a hit that the saucer brings you a souvenir from every stop on the way home.",
            "success": "A thank-you note arrives, and a tiny keyring shaped like a comet.",
            "mild_success": "It gets there, folded wrong, but they manage.",
            "mild_failure": "It comes back marked 'no such place in space'.",
            "failure": "You send a map of the local bus routes by mistake.",
            "critical_failure": "The postage to deep space is ruinous and the map arrives upside down.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Pretend you never got it",
            "description": "Not your galaxy, not your problem",
            "critical_success": "A second postcard says they found their own way, and thank you for believing in them.",
            "success": "Nothing else arrives. Presumably all is well.",
            "mild_success": "A faint honk from the sky at midnight suggests they got there.",
            "mild_failure": "Postcards keep coming, each sadder than the last.",
            "failure": "The driver turns up to ask in person why you didn't answer.",
            "critical_failure": "The saucer hovers over your bed all night with its indicator ticking.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "selfish",
        },
    ],
}
