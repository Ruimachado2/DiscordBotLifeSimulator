# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_couples_costume [relationships/couples_costume.py]: swap_costumes_in_the_taxi on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows rel_couples_costume, when "swap_costumes_in_the_taxi" went badly.

EVENT = {
    "id": "after_rel_couples_costume",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_couples_costume",
        "option": "swap_costumes_in_the_taxi",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "Half Salt, Half Sweep",
    "description": "The **costume swap in the taxi** went so badly that everyone has heard about it. A woman from the fancy dress shop has tracked you down. She'd like a photo of the disaster for her window, under the words 'DON'T LET THIS BE YOU'.",
    "options": [
        {
            "label": "Pose for the window",
            "description": "Recreate the whole sorry tangle.",
            "critical_success": "Your tragic face is so good that customers queue round the block. She pays you handsomely.",
            "success": "You strike the pose, she pays you a modest fee and you're strangely proud.",
            "mild_success": "The photo's lovely, but you're in her window until spring.",
            "mild_failure": "You pose, and she gets your worst side. All of it is your worst side.",
            "failure": "You get stuck in the salt shaker again, live, with the shop full.",
            "critical_failure": "The photo ends up on the side of a bus. It goes past your house every half hour.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"failure": "+XS"},
            "critical_failure_effects": {"stress": 25},
        },
        {
            "label": "Ask for a discount instead",
            "description": "Your shame should be worth something.",
            "critical_success": "She gives you free costume hire for life and a very good pirate hat.",
            "success": "You get money off your next costume and a sincere apology for asking.",
            "mild_success": "You get ten per cent off, on weekdays, for hats.",
            "mild_failure": "She offers you a free false nose and will go no higher.",
            "failure": "She says people who fall out of taxis pay a deposit.",
            "critical_failure": "You haggle so long that she hires you a horse costume out of spite, and bills you.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Say it was somebody else",
            "description": "Deny everything, with a straight face.",
            "critical_success": "She believes you completely and apologises, with cake.",
            "success": "She squints, shrugs and goes to find the real culprit.",
            "mild_success": "She half believes you. She leaves her card just in case.",
            "mild_failure": "'You've still got salt in your ear,' she says.",
            "failure": "She produces the video and watches it with you, twice.",
            "critical_failure": "You deny it so loudly that a crowd forms, and somebody in it has the video on a big screen.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "critical_failure_effects": {"social": -25},
        },
    ],
}
