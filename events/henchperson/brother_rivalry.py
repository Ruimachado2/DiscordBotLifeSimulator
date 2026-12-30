# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_hench_brother_rivalry [henchperson/after_hench_brother_rivalry.py]: settle_it_with_a_fetching_contest on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The little brother was there first.

EVENT = {
    "id": "hench_brother_rivalry",
    "title": "I Was Here First",
    "description": "Your little brother has made a badge that says CHIEF HENCH and is sitting in {hench}'s chair. He says he's been fetching things for you since he could walk.",
    "weight": 3,
    "conditions": {
        "flags": ["has_henchperson"],
    },
    "options": [
        {
            "label": "Give him a junior post",
            "description": "Unpaid. Snacks included.",
            "critical_failure": "He stages a coup, and {hench} joins it.",
            "failure": "He sacks {hench}.",
            "mild_failure": "He won't accept anything below Chief.",
            "mild_success": "He accepts, sulkily, with a smaller badge.",
            "success": "{hench} takes him under their wing.",
            "critical_success": "They become a brilliant team, and you barely have to lift a finger.",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["hench_loyalty_up"],
            },
            "failure_sets": {
                "flags": ["hench_loyalty_down"],
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Settle it with a fetching contest",
            "description": "First to the kettle.",
            "critical_failure": "They collide and take the kitchen with them.",
            "failure": "You have to referee all day.",
            "mild_failure": "A dead heat, four times.",
            "mild_success": "{hench} wins, narrowly.",
            "success": "A thrilling contest, and you get a lot of tea.",
            "critical_success": "They fetch you things you didn't know you'd lost.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
