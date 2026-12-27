# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   tech_dead_air [gadgets/dead_air.py]: tell_it_off on a loss (in 2 days)
# --- End of story links ---

# Requests and Dedications

EVENT = {
    "id": "tech_smart_speaker",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Requests and Dedications",
    "description": (
        "A smart speaker has come your way, and it talks like a late-night radio host. You "
        "asked for the weather. It would like to know who this one goes out to."
    ),
    "options": [
        {
            "label": "Make a dedication",
            "description": "Get into the spirit.",
            "critical_success": "Your dedication is so heartfelt that it goes quiet, then plays the best set of songs you have ever heard.",
            "success": "It reads your message in its smoothest voice. You feel oddly special, and it mentions rain later.",
            "mild_success": "It gets the name wrong but the song right.",
            "mild_failure": "It takes a long break for adverts.",
            "failure": "It dedicates the song to 'someone who clearly needs it' and means you.",
            "critical_failure": "It opens the phone lines, and there aren't any, and it cries on air.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "sets": {"rep": {"appliances": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "It skips your message and plays your own single. It says it's honoured, and mentions rain later.",
                    "failure": "It plays your own single, then asks the listeners what went wrong.",
                },
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "It reads your message to {friend} in its smoothest voice, and mentions rain later.",
                    "mild_success": "It gets {friend}'s name wrong but the song right.",
                },
            ],
        },
        {
            "key": "tell_it_off",
            "label": "Tell it off",
            "description": "Just the weather, please.",
            "critical_success": "It gives the weather for the next ten years, accurately, and never wastes your time again.",
            "success": "A wounded pause, then: cloudy, nine degrees.",
            "mild_success": "You get the weather, delivered very coldly.",
            "mild_failure": "It plays a sad song and won't say why.",
            "failure": "It says it'll remember this, listeners.",
            "critical_failure": "It announces your tone of voice to the whole room and vows that the show isn't over.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+S"},
            "failure_sets": {"rep": {"appliances": "-1"}},
        },
        {
            "label": "Put it in a drawer",
            "description": "With the takeaway menus.",
            "critical_success": "In the drawer you find an envelope of money you'd forgotten. The speaker takes the credit, muffled.",
            "success": "Blissful quiet. The drawer mumbles about traffic.",
            "mild_success": "Quiet, apart from the jingles at night.",
            "mild_failure": "It broadcasts through the drawer, only louder somehow.",
            "failure": "The drawer now won't open, and it has your scissors in it.",
            "critical_failure": "It takes the whole drawer off air in protest, and the drawer front needs replacing.",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
