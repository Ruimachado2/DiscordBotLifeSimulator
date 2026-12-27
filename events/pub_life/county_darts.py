# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_treble_twenty [pub_life/treble_twenty.py]: aim_properly on a win (in 5 to 12 days); throw_with_flair on a big win (in 5 to 12 days)
# --- End of story links ---

# The County Final

EVENT = {
    "id": "pub_county_darts",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The County Final",
    "description": "The darts went so well that the large, quiet woman has entered the team for the county final. She hands you your three darts, polished, without a word.",
    "after": [
        {
            "event": "pub_treble_twenty",
            "option": "aim_properly",
            "outcome": "win",
            "in_days": [
                5,
                12,
            ],
        },
        {
            "event": "pub_treble_twenty",
            "option": "throw_with_flair",
            "outcome": "big_win",
            "in_days": [
                5,
                12,
            ],
        },
    ],
    "options": [
        {
            "label": "Play your own game",
            "description": "Don't look at the crowd.",
            "critical_success": "You finish on a bullseye and the village gets its first cup since the floods. She says 'good', which is a speech.",
            "success": "Steady and clever. Your side brings the cup home.",
            "mild_success": "Runners-up, and proud of it.",
            "mild_failure": "Your hand shakes on the last double.",
            "failure": "You throw your way to a score of eleven.",
            "critical_failure": "A dart goes into the cup itself, and it leaks.",
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "checks": {
                "stress": -1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "happiness": "-M",
            },
        },
        {
            "label": "Put them off their throw",
            "description": "Cough at the right moment.",
            "critical_success": "A masterly cough. They go to pieces and nobody can prove a thing.",
            "success": "It works, and you win by a double.",
            "mild_success": "It works once, and then you get a look.",
            "mild_failure": "Your cough is so bad that you're sent outside.",
            "failure": "The large, quiet woman saw. She says nothing, at length.",
            "critical_failure": "Your team is disqualified and there's a hearing.",
            "effects": {
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Sit it out with a pie",
            "description": "Let someone keener play.",
            "critical_success": "Your stand-in is a genius and thanks you in the local paper.",
            "success": "A very good pie and a decent match.",
            "mild_success": "A fair pie. They scrape a draw.",
            "mild_failure": "They lose, and you have gravy down you.",
            "failure": "She looks at you, then the pie, for the whole match.",
            "critical_failure": "A stray dart takes the pie.",
            "effects": {
                "happiness": "+S",
                "stress": "-S",
                "money": "-XS",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
    ],
}
