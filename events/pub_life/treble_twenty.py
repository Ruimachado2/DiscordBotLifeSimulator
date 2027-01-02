# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_county_darts [pub_life/county_darts.py]: aim_properly on a win (in 5 to 12 days); throw_with_flair on a big win (in 5 to 12 days)
# --- End of story links ---

# Treble Twenty or Nothing

EVENT = {
    "id": "pub_treble_twenty",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Treble Twenty or Nothing",
    "description": "The darts team is one short. A large, quiet woman hands you three darts and says the village hasn't beaten the next one along since the floods.",
    "options": [
        {
            "label": "Throw with flair",
            "description": "Eyes shut. Spin round.",
            "critical_success": "One hundred and eighty, backwards. They carry you round the pub twice.",
            "success": "Two darts find the treble and the third looks good doing it.",
            "mild_success": "One lands in the twenty, the others in the general area.",
            "mild_failure": "All three hit the scoreboard.",
            "failure": "A dart pins a man's flat cap to the wall.",
            "critical_failure": "A dart goes through the barometer, which has been accurate since 1901.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S", "stress": 15},
            "money_lost": {"critical_failure": "-S"},
            "critical_success_sets": {"flags": ["mood_pumped"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_goose_at_the_bar",
                                "option": "challenge_it_at_darts",
                            },
                        ],
                    },
                    "success": "You've faced a goose across a dartboard. Two find the treble and the third looks good doing it.",
                    "failure": "It isn't a goose, so you relax far too much. A dart pins a man's flat cap to the wall.",
                },
            ],
        },
        {
            "label": "Aim properly",
            "description": "Tongue out, elbow level.",
            "critical_success": "You finish on a bullseye to win the match. A legend is born.",
            "success": "Steady scoring sees your side through.",
            "mild_success": "You finally hit the double one after eleven goes. It still counts.",
            "mild_failure": "You miss the double one until the other side feel sorry for you.",
            "failure": "You score too many points three times in a row.",
            "critical_failure": "You miss the board, the wall and, somehow, the pub.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Offer to keep score",
            "description": "Chalk is safer.",
            "critical_success": "Your sums are so quick and neat the landlord slips you something for your trouble.",
            "success": "Flawless chalking. Nobody argues.",
            "mild_success": "One sum is wrong, in your own team's favour, and you keep quiet.",
            "mild_failure": "You get chalk all over your face.",
            "failure": "Your subtraction starts a feud.",
            "critical_failure": "You add instead of subtract all night and the match has to be replayed.",
            "difficulty": "easy",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
