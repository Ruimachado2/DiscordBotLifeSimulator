# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_dragon_hoard_inventory [cast/dragon_hoard_inventory.py]: count_it_all_with_him on a win (in 5 to 15 days)
# --- End of story links ---

# Having counted his hoard, the character is now trusted with sums.

EVENT = {
    "id": "cast_dragon_assessor",
    "title": "Honorary Assistant Assessor",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "cast": {
            "dragon": "met",
        },
    },
    "after": {
        "event": "cast_dragon_hoard_inventory",
        "option": "count_it_all_with_him",
        "outcome": "win",
        "in_days": [
            5,
            15,
        ],
    },
    "once": True,
    "description": "A scroll arrives with a seal the size of a saucer. {dragon} was so taken with your counting that he has made you Honorary Assistant Assessor, unpaid, for the afternoon.\n\nThe first case is a man with four hundred gnomes and no receipts.",
    "options": [
        {
            "label": "Count the gnomes fairly",
            "description": "Every last little hat.",
            "critical_success": "You find the man is owed money. {dragon} has never seen such a thing, and is so thrilled that he pays you a bonus.",
            "success": "The tally is exact. {dragon} shakes your whole arm and buys you lunch.",
            "mild_success": "You get it right to within a few gnomes.",
            "mild_failure": "You count one gnome twice and have to start again.",
            "failure": "You lose your place at gnome three hundred and something. {dragon} sighs smoke.",
            "critical_failure": "You knock the first gnome into the second, and so on, for all four hundred.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "dragon": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "dragon": "-1",
                },
            },
        },
        {
            "label": "Look the other way on a few",
            "description": "They're only small.",
            "critical_success": "You find that they're only decorations, so there is no tax, and prove it. {dragon} is beaten by the rules and loves it.",
            "success": "The man is grateful and {dragon} doesn't notice a thing.",
            "mild_success": "{dragon} notices, but decides he didn't.",
            "mild_failure": "The man points out the missed ones himself, to be helpful.",
            "failure": "{dragon} counts after you. He always counts after people.",
            "critical_failure": "The gnomes were numbered. {dragon} fines you for your cheating.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "cast": {
                    "dragon": "-1",
                },
            },
            "failure_sets": {
                "cast": {
                    "dragon": "-2",
                },
            },
        },
        {
            "label": "Resign on the spot",
            "description": "Quit while you're honorary.",
            "critical_success": "{dragon} accepts with a tear and presents you with a retirement spoon that turns out to be silver.",
            "success": "He understands. Not everyone is made for the life.",
            "mild_success": "He accepts, once you've filled in a short form.",
            "mild_failure": "The form is not short.",
            "failure": "He takes it personally and counts your spoons, to make a point.",
            "critical_failure": "He says resignations need a month's notice, and sits down to wait it out.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "failure_sets": {
                "cast": {
                    "dragon": "-1",
                },
            },
        },
    ],
}
