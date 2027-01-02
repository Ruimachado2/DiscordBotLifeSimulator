# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fair_helter_skelter [funfair/after_fair_helter_skelter.py]: down_head_first on a win (in 2 to 8 days)
#   after_fair_helter_skelter_badly [funfair/after_fair_helter_skelter_badly.py]: down_head_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Mat Number Seven

EVENT = {
    "id": "fair_helter_skelter",
    "stages": ["adult", "senior"],
    "title": "Mat Number Seven",
    "description": (
        "You've been handed a scratchy mat and pointed at the helter-skelter stairs. There "
        "are a great many stairs. A child behind you says you'll never do it."
    ),
    "options": [
        {
            "label": "Down head first",
            "description": "Show the child.",
            "critical_success": "You fly out of the bottom of the slide, land on your feet and take a bow. The child asks for your autograph.",
            "success": "A magnificent, whooping descent. The child is silenced.",
            "mild_success": "You go down at a fair pace and arrive mostly in the right order.",
            "mild_failure": "Your mat leaves without you halfway down.",
            "failure": "You reach the bottom with friction burns and very little dignity.",
            "critical_failure": "You shoot off the end, through a tent flap and into a brass band.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Slowly, feet first",
            "key": "sedately_feet_first",
            "description": "Enjoy the view.",
            "critical_success": "You glide down so gracefully that the organ player changes tune to suit you.",
            "success": "A lovely spiral, with views of the whole fair and one excellent argument.",
            "mild_success": "You stick twice and shuffle, but you get there.",
            "mild_failure": "You stop halfway and have to be pushed by the child.",
            "failure": "You get stuck at the second bend. A queue forms. The queue is not happy.",
            "critical_failure": "You get so firmly stuck that the fire brigade comes and takes photos to teach new firefighters.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Walk back down",
            "description": "Past everybody.",
            "critical_success": "Halfway down you find a purse, hand it in and are given a reward. The child calls you a hero.",
            "success": "You descend with your head high. Several others quietly follow.",
            "mild_success": "It takes a while, with a lot of breathing in.",
            "mild_failure": "The child narrates your retreat to the entire queue.",
            "failure": "You trip on the third stair from the bottom, after all that.",
            "critical_failure": "The man on the gate refuses to give you anything back and keeps the mat as evidence against you.",
            "money_gained": {"critical_success": "+S"},
            "difficulty": "easy",
            "effects": {"fitness": "+XS"},
        },
    ],
}
