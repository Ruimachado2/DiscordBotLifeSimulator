# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_overdue_library_book [time_travel/overdue_library_book.py]: hide_it_at_the_back_of_the_wardrobe on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows time_overdue_library_book, when "hide_it_at_the_back_of_the_wardrobe" went badly.

EVENT = {
    "id": "after_time_overdue_library_book",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_overdue_library_book",
        "option": "hide_it_at_the_back_of_the_wardrobe",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Collector from 2193",
    "description": "**Hiding the overdue library book** did not go unnoticed. A polite young woman in a foil cardigan is on the step, holding a clipboard from 4 March 2193. She'd like a word about your wardrobe.",
    "options": [
        {
            "label": "Hand the book over",
            "description": "Don't argue.",
            "critical_success": "She's so thrilled to get it back that she cancels all the fines and pays you a reward for finding it.",
            "success": "She stamps it, thanks you and vanishes before lunch.",
            "mild_success": "She takes it, with a short remark about the state of the cover.",
            "mild_failure": "She takes the book and charges you for the creases.",
            "failure": "She counts every day until 2193 as late, somehow.",
            "critical_failure": "She takes the book, the fine and your favourite jumper as 'evidence'.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-S", "failure": "-M", "critical_failure": "-M"},
        },
        {
            "label": "Ask to renew it",
            "description": "Every library allows that.",
            "critical_success": "She renews it until the end of time and recommends a sequel you'll love.",
            "success": "Renewed. She even admires your bookmark.",
            "mild_success": "Renewed for a week, from a week that's already gone.",
            "mild_failure": "Someone else has reserved it: you, apparently.",
            "failure": "Renewals aren't invented again until 2205.",
            "critical_failure": "She renews you instead, and you're now due back on Friday.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Say you've never seen it",
            "description": "What book? What wardrobe?",
            "critical_success": "She believes you, apologises and leaves you a futuristic pen as compensation.",
            "success": "She frowns at her clipboard and tries next door.",
            "mild_success": "She'll 'make a note'. It's a long note.",
            "mild_failure": "The book calls out from the bedroom.",
            "failure": "She has footage from the future of you saying this.",
            "critical_failure": "She moves into your hall to wait until you remember, and eats your biscuits.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
