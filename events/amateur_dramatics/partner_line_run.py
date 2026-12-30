# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_play_partner_line_run [amateur_dramatics/after_play_partner_line_run.py]: mumble_it_through on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Running Lines at Home

EVENT = {
    "id": "play_partner_line_run",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Running Lines at Home",
    "description": "{partner} has agreed to hear your lines. You're playing a jealous duke and the scene goes on a bit.",
    "conditions": {
        "partner": [
            "dating",
            "married",
        ],
    },
    "options": [
        {
            "label": "Give it everything",
            "description": "Full duke.",
            "critical_success": "{partner} is swept off their feet and demands the whole thing again, with the cape.",
            "success": "{partner} is genuinely impressed, and tells people.",
            "mild_success": "{partner} enjoys the first half.",
            "mild_failure": "{partner} falls asleep during the big speech.",
            "failure": "The neighbours think it's a real row.",
            "critical_failure": "You shout a line about betrayal just as {partner}'s mother rings.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "critical_success_sets": {
                "flags": [
                    "mood_in_love",
                ],
            },
            "critical_success_effects": {
                "happiness": "+S",
            },
        },
        {
            "label": "Let them play the duke",
            "description": "Swap parts.",
            "critical_success": "{partner} is astonishing and joins the society. You're a double act now.",
            "success": "{partner} does a voice and you both collapse laughing.",
            "mild_success": "{partner} is good at it, annoyingly.",
            "mild_failure": "{partner} keeps stopping to criticise the writing.",
            "failure": "{partner} takes the insults in the script personally.",
            "critical_failure": "{partner} is so much better than you that the director swaps you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
        },
        {
            "label": "Mumble it through",
            "description": "Just the cues.",
            "critical_success": "Somehow you learn the lot, and there's time left for a lovely evening.",
            "success": "Lines learnt, telly watched.",
            "mild_success": "Most of them stick.",
            "mild_failure": "You learn {partner}'s lines instead of yours.",
            "failure": "Nothing goes in.",
            "critical_failure": "You learn it all wrong, confidently, in a way that can't be undone.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
