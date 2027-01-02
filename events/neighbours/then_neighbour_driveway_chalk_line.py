# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_driveway_chalk_line [neighbours/after_neighbour_driveway_chalk_line.py]: draw_a_hopscotch_over_everything on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_driveway_chalk_line, when "draw_a_hopscotch_over_everything" went well.

EVENT = {
    "id": "then_neighbour_driveway_chalk_line",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_driveway_chalk_line",
        "option": "draw_a_hopscotch_over_everything",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Hopscotch Championship",
    "description": "Your hopscotch game, drawn over the chalk line, has been a success. Now there is talk of **a championship**, and the neighbours want to know if you'll run it.",
    "options": [
        {
            "label": "Organise it",
            "description": "Heats, finals, rosettes",
            "critical_success": "It's the event of the season, everyone hops themselves silly and the entry money is very pleasing.",
            "success": "A happy afternoon with no lines argued over.",
            "mild_success": "A decent turnout and a long dispute about one square.",
            "mild_failure": "Nobody can agree on the rules.",
            "failure": "It rains off the whole course.",
            "critical_failure": "The final ends in a fight with sticks of chalk, and a flowerpot gets broken.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Compete yourself",
            "description": "Hop for glory",
            "critical_success": "You win by a mile, lift the rosette and feel ten years younger.",
            "success": "A fine performance and aching calves.",
            "mild_success": "You go out in the semi-final, grinning.",
            "mild_failure": "You land on number seven with both feet.",
            "failure": "You wobble out in the first round.",
            "critical_failure": "You turn an ankle and take a neighbour down with you.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Wash it all away",
            "description": "Finish while it's good",
            "critical_success": "You all scrub together, share bacon rolls and the drive has never looked so friendly.",
            "success": "A clean drive and a fresh start.",
            "mild_success": "Most of it comes off.",
            "mild_failure": "A child cries.",
            "failure": "They draw it again, over your doorstep.",
            "critical_failure": "You slip with the bucket and soak the neighbour's best shoes.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
