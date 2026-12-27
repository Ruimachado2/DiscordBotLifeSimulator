# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_sofa_door [home_life/sofa_door.py]: keep_it_on_the_pavement on a win (in 3 to 8 days)
# --- End of story links ---

# The sofa has found a following.

EVENT = {
    "id": "home_pavement_sofa",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pavement Sofa",
    "after": {
        "event": "home_sofa_door",
        "option": "keep_it_on_the_pavement",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "description": "The sofa you left on the pavement has become a place. People queue for a sit. Somebody has brought it a lamp, and there's a woman on it who says she's only here till her bus, which was Sunday.",
    "options": [
        {
            "label": "Run it as a lounge",
            "description": "With a tin for donations.",
            "critical_success": "It's written up as the town's finest lounge and the tin fills twice over.",
            "success": "A steady trickle of sitters and coins.",
            "mild_success": "Mostly buttons in the tin.",
            "mild_failure": "Somebody spills soup on it.",
            "failure": "The council wants a licence for the lamp.",
            "critical_failure": "The tin walks off, and so does a cushion.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Join the queue for a sit",
            "description": "It's your sofa, but fair's fair.",
            "critical_success": "Your turn comes at sunset and it's the finest sit of your life.",
            "success": "A lovely chat with total strangers.",
            "mild_success": "You get the arm.",
            "mild_failure": "Your turn is interrupted by rain.",
            "failure": "You're told you've had your go.",
            "critical_failure": "The queue turns on you for pushing in.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Wrestle it indoors at last",
            "description": "Enough.",
            "critical_success": "The crowd lifts it in through the window in one go, to cheers.",
            "success": "It goes in somehow. Nobody measures anything.",
            "mild_success": "It's in, on its side.",
            "mild_failure": "It's in, apart from one leg.",
            "failure": "It wedges in the doorway with a stranger still on it.",
            "critical_failure": "The door frame splits and you pay for the joiner.",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
