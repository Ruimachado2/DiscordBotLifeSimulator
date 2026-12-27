# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_review [amateur_dramatics/review.py]: write_a_reply on high failure (in 4 to 10 days)
# May book:
#   play_critics_play [amateur_dramatics/critics_play.py]: invite_him_to_tea on a win (in 6 to 15 days)
# --- End of story links ---

# The Third Letter

EVENT = {
    "id": "play_third_letter",
    "title": "The Third Letter",
    "description": "The critic has replied to your reply. The paper has given the quarrel its own column, between the pet obituaries and the tyres, and they're holding space for your answer.",
    "after": {
        "event": "play_review",
        "option": "write_a_reply",
        "outcome": "failure",
        "in_days": [4, 10],
    },
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "options": [
        {
            "label": "Hit back harder",
            "description": "He started it.",
            "critical_success": "One sentence. He lays down his pen, then asks if you'd like to share the column, for money.",
            "success": "A crushing answer. The chip shop quotes you now.",
            "mild_success": "A decent jab, printed very small.",
            "mild_failure": "You misspell his name.",
            "failure": "He prints your letter with marks out of ten.",
            "critical_failure": "The pet obituaries come out on his side.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "difficulty": "hard",
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Invite him to tea",
            "description": "End it with cake.",
            "critical_success": "He turns out to be shy and lovely, and his next review calls you 'a triumph, and bakes'.",
            "success": "A truce over scones.",
            "mild_success": "He comes, eats and reserves judgement.",
            "mild_failure": "He reviews the scones.",
            "failure": "He reviews your front room, at length.",
            "critical_failure": "He writes up the whole visit as 'At Home With A Question Mark'.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
        {
            "label": "Let him have the last word",
            "description": "Somebody has to stop.",
            "critical_success": "He fills the column with silence, can't bear it and writes that you're the bigger person.",
            "success": "It fizzles out beside a tyre advert.",
            "mild_success": "He crows for a week.",
            "mild_failure": "Readers write in to ask if you're all right.",
            "failure": "He declares victory with a small trophy drawing.",
            "critical_failure": "He writes a fourth letter on your behalf.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
