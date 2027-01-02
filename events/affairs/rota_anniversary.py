# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_the_rota [affairs/the_rota.py]: make_a_colour_coded_calendar on a win (in 8 to 20 days)
# --- End of story links ---

# Follows the colour-coded calendar that kept the peace.

EVENT = {
    "id": "affair_rota_anniversary",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Happy Calendar Day",
    "description": "The colour-coded calendar has lasted longer than anyone expected. The group chat would like to mark the occasion.\n\nThere is bunting. There is a cake in the shape of a week. {lover} has asked whether you're making a speech.",
    "conditions": {"lovers": {"min": 2}},
    "after": {
        "event": "affair_the_rota",
        "option": "make_a_colour_coded_calendar",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "options": [
        {
            "label": "Make a speech",
            "description": "One paragraph each, the same length.",
            "critical_success": "Everyone cries, including a passing waiter. They vote to give you one whole day a week to yourself.",
            "success": "The speech goes down warmly and nobody counts the words.",
            "mild_success": "Nobody is upset, though somebody did count the words.",
            "mild_failure": "You mix up two funny stories and there's a long silence in one corner. Then the person in that corner gets up and goes home for good.",
            "failure": "You use the wrong name in the toast. {lover} leaves with the cake knife still in the cake.",
            "critical_failure": "You read the group chat's private nicknames aloud. {lover} leaves and the rest have questions.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_sets": {"lovers": "-1"},
        },
        {
            "label": "Cut the cake into exact slices",
            "description": "With a ruler.",
            "critical_success": "The slices are so exactly equal that the group applauds and somebody frames the ruler.",
            "success": "Everyone gets the same slice. Peace.",
            "mild_success": "Nearly equal. You give up your own slice to fix it.",
            "mild_failure": "One slice has the cherry. There is a discussion about the cherry.",
            "failure": "The cake collapses on {lover}'s colour only, and they see a message in it.",
            "critical_failure": "The ruler was in inches and the calendar in centimetres. Nobody can explain why this matters so much.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Hide in the kitchen",
            "description": "It's their party, really.",
            "critical_success": "They get on so well without you that you have a whole evening off, with cake.",
            "success": "You do the washing up and hear them all laughing. It's rather nice.",
            "mild_success": "They find you eventually and make you wear a paper hat.",
            "mild_failure": "They decide you're sulking and hold a meeting about it.",
            "failure": "They add a new column to the calendar headed 'your behaviour'.",
            "critical_failure": "They rewrite the whole calendar without you. You now have Wednesdays, alone, doing their laundry.",
            "effects": {"stress": "-M"},
        },
    ],
}
