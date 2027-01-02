# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_mistaken_athlete [sports_and_competitions/mistaken_athlete.py]: play_like_your_life_depends_on_it, become_the_goalkeeper (in 8 to 25 days); sign_the_contract_quickly on a win (in 8 to 25 days)
# --- End of story links ---

# Big Steve Calls
# Follows being mistaken for a professional.

EVENT = {
    "id": "sport_big_steve_calls",
    "once": True,
    "after": [
        {
            "event": "sport_mistaken_athlete",
            "option": "play_like_your_life_depends_on_it",
            "outcome": "any",
            "in_days": [8, 25],
        },
        {
            "event": "sport_mistaken_athlete",
            "option": "sign_the_contract_quickly",
            "outcome": "win",
            "in_days": [8, 25],
        },
        {
            "event": "sport_mistaken_athlete",
            "option": "become_the_goalkeeper",
            "outcome": "any",
            "in_days": [8, 25],
        },
    ],
    "title": "The Real Big Steve",
    "description": "The doorbell. It's Big Steve, the real one, filling the whole doorway.\n\nHe is holding the shirt with his name on it, the one you wore. 'They keep asking about the other me,' he says, in a very small voice.",
    "options": [
        {
            "label": "Coach him",
            "description": "Teach him your style, whatever it was.",
            "critical_success": "He scores with his face the next Saturday and names the move after you. The club sends you a signed shirt.",
            "success": "A happy afternoon in the garden. He leaves a bigger, braver Steve.",
            "mild_success": "He picks up your worst habit and is delighted with it.",
            "mild_failure": "He cannot work out how you did it with a straight face.",
            "failure": "He breaks the fence, the shed and your confidence.",
            "critical_failure": "You demonstrate a header into the washing line and he copies it on live television.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": {
                            "event": "sport_mistaken_athlete",
                            "option": "sign_the_contract_quickly",
                            "outcome": "win",
                        }
                    },
                    "success": "You give some of the money back in the form of lunch and lessons. He says it is the fairest deal anyone has offered him.",
                    "failure": "He reminds you, gently and at great length, that the contract had his name on it.",
                }
            ],
        },
        {
            "label": "Stand in one more time",
            "description": "He's got a dentist appointment.",
            "critical_success": "You play brilliantly. Both Big Steves get a standing ovation.",
            "success": "You just about manage ninety minutes and collect a match fee.",
            "mild_success": "You come off at half time with a note.",
            "mild_failure": "The fans notice you have shrunk.",
            "failure": "You score in the wrong goal. They look at the shirt, then at you, then at the shirt.",
            "critical_failure": "Your disguise is found out in the middle of the match and the mascot chases you off the pitch.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"money": "+L", "fitness": "+S"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
        },
        {
            "label": "Make him a cup of tea",
            "description": "He looks like he needs one.",
            "critical_success": "He cries, you cry, and you get a season of free seats beside his nan.",
            "success": "He talks it all out and goes home feeling like a whole Steve again.",
            "mild_success": "He drinks all your milk and feels a bit better.",
            "mild_failure": "He sits on the little chair. It was a good chair.",
            "failure": "He falls asleep on the sofa until Thursday.",
            "critical_failure": "He decides to move in for a bit, to 'find himself'.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
