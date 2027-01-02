# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_top_tier [weddings/top_tier.py]: any option except give_it_straight_back on a win (in 12 to 25 days)
# --- End of story links ---

# Paper Anniversary

EVENT = {
    "id": "wed_first_anniversary",
    "title": "Paper Anniversary",
    "description": "The newlyweds' first anniversary has come round, somehow already. They are on your doorstep in matching jumpers, asking after the top part of their wedding cake.",
    "after": [
        {
            "event": "wed_top_tier",
            "option": "freeze_it_properly",
            "outcome": "win",
            "in_days": [
                12,
                25,
            ],
        },
        {
            "event": "wed_top_tier",
            "option": "just_one_slice_a_week",
            "outcome": "win",
            "in_days": [
                12,
                25,
            ],
        },
    ],
    "options": [
        {
            "label": "Thaw it with ceremony",
            "description": "Candles and everything.",
            "critical_success": "It tastes as good as the day. They cry, you cry, and they insist you keep half.",
            "success": "Served and enjoyed. You are declared the finest cake keeper in the county.",
            "mild_success": "A bit chewy, but they're being brave about it.",
            "mild_failure": "It's still frozen in the middle. They suck their slices politely.",
            "failure": "It slumps into a puddle of marzipan on the good plate.",
            "critical_failure": "You've thawed the shepherd's pie. It had a ribbon on it and everything.",
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Bake a matching one",
            "description": "To go alongside, just in case.",
            "critical_success": "Yours is better. They ask you to do their fifth, tenth and fiftieth.",
            "success": "Two cakes are better than one. Everybody goes home sticky and pleased.",
            "mild_success": "It's a bit flat, but they like that you tried.",
            "mild_failure": "It's the wrong flavour, and they mention which was the right one twice.",
            "failure": "Your cake sinks, and takes the mood with it.",
            "critical_failure": "You ice it with the wrong tube. It was the glue for sealing round the bath.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Pretend you've moved",
            "conduct": "shifty",
            "description": "Hide behind the sofa.",
            "critical_success": "They leave a card saying keep it, it's yours. A whole cake top, and no need to feel bad.",
            "success": "They go away happy enough to try again next year.",
            "mild_success": "They leave, but they've definitely seen your feet.",
            "mild_failure": "They wait on the step for an hour, singing.",
            "failure": "Your phone goes off behind the sofa. They're looking straight at you.",
            "critical_failure": "They let themselves in with the spare key to check the freezer.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
    ],
}
