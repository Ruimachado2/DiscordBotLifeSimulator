# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thimbledown_ant_column [thimbledown/ant_column.py]: talk_to_the_ant_queen on high success (in 3 to 7 days)
# May book:
#   thimbledown_queens_second_tour [thimbledown/queens_second_tour.py]: offer_her_a_tour_instead on a win (in 3 to 8 days)
# --- End of story links ---

# Thimbledown: the ant queen collects.

EVENT = {
    "id": "thimbledown_queens_tenth",
    "title": "The Queen Comes for Her Tenth",
    "after": {
        "event": "thimbledown_ant_column",
        "option": "talk_to_the_ant_queen",
        "outcome": "success",
        "in_days": [3, 7],
    },
    "forms": ["miniature"],
    "place": "thimbledown",
    "description": "The ant queen has arrived in person, carried on a bed made from a sticking plaster, to collect the tenth of the crumbs you agreed. The village's baker has, this very morning, sat on them.",
    "options": [
        {
            "label": "Explain about the baker",
            "description": "Honesty, then ducking.",
            "critical_success": "She laughs so much that she lets you off for the whole year and leaves you a button for the entertainment.",
            "success": "She accepts flat crumbs. They travel better.",
            "mild_success": "She takes half now and the rest with interest.",
            "mild_failure": "She asks to speak to the baker, at length.",
            "failure": "She doesn't believe in bakers who sit.",
            "critical_failure": "She takes the baker.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"flags": ["pocket_buttons"]},
        },
        {
            "label": "Go foraging for more",
            "description": "There's a whole patio up there.",
            "critical_success": "You return with an entire crisp. The queen knights you with a feeler.",
            "success": "A fine haul. The treaty holds.",
            "mild_success": "Just enough, if nobody looks closely.",
            "mild_failure": "You bring back grit.",
            "failure": "A sparrow chases you home empty-handed.",
            "critical_failure": "You lead the sparrow straight to the village.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Offer her a tour instead",
            "description": "Culture is as good as crumbs.",
            "critical_success": "She loves the bottle-top museum so much that she moves her summer palace next door and pays rent in buttons.",
            "success": "A very successful visit.",
            "mild_success": "She's tired by the second matchbox.",
            "mild_failure": "She sits on the mayor's hat.",
            "failure": "She finds the sugar store, which wasn't on the tour.",
            "critical_failure": "She declares the whole tour part of her tenth.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "critical_success_sets": {"flags": ["pocket_buttons"]},
        },
    ],
}
