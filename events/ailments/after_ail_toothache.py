# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_toothache [ailments/toothache.py]: tie_it_to_a_door on a loss (in 2 to 8 days)
# May book:
#   then_ail_toothache [ailments/then_ail_toothache.py]: try_old_agnes_s_clove_remedy on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ail_toothache, when "tie_it_to_a_door" went badly.

EVENT = {
    "id": "after_ail_toothache",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_toothache",
        "option": "tie_it_to_a_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Door Method, Revisited",
    "description": "Your attempt to **tie your aching tooth to a door** did not go to plan. The door now looks at you, and your mouth would like a word.",
    "options": [
        {
            "label": "See a proper dentist",
            "description": "No string this time",
            "critical_success": "A cancellation! A kind dentist sorts you out before the chair is warm and gives you a sticker.",
            "success": "It's dealt with quickly and gently. Wonderful.",
            "mild_success": "It's sorted, after a long lecture about doors.",
            "mild_failure": "You're booked in for a date so far off it sounds made up.",
            "failure": "The dentist laughs so much at the string that he has to sit down, and then it's closing time.",
            "critical_failure": "The drill, the bill and the lecture all arrive together.",
            "effects": {"health": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "money_lost": {"success": "-S", "mild_success": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Try Old Agnes's clove remedy",
            "description": "A paste in a jam jar, no questions",
            "critical_success": "The ache vanishes and your breath smells of Christmas. You've never felt better.",
            "success": "The paste numbs it nicely and you sleep.",
            "mild_success": "It helps, though everything tastes of clove for a week.",
            "mild_failure": "You use too much and can't feel your own chin.",
            "failure": "The jar was chutney. The tooth is furious.",
            "critical_failure": "The paste turns your tongue green and the ache simply moves next door.",
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
        },
        {
            "label": "Live on soup and patience",
            "description": "Nothing harder than a noodle",
            "critical_success": "A week of glorious soups settles everything and you become rather good at leek and potato.",
            "success": "The tooth calms down while you slurp.",
            "mild_success": "It mostly settles, but you miss toast very much.",
            "mild_failure": "You bite a crouton without thinking and see stars.",
            "failure": "Soup, soup, soup. The ache stays and your spirits do not.",
            "critical_failure": "A rogue bone in the broth finds exactly the worst spot.",
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
        },
    ],
}
