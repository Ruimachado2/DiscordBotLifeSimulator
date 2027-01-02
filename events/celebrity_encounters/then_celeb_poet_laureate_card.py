# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_poet_laureate_card [celebrity_encounters/after_celeb_poet_laureate_card.py]: read_all_twelve_pages on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_poet_laureate_card, when "read_all_twelve_pages" went well.

EVENT = {
    "id": "then_celeb_poet_laureate_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_poet_laureate_card",
        "option": "read_all_twelve_pages",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Reading at the Library",
    "description": "You **gave Ottoline Marsh's long poem a proper read**. Now she's giving a reading at the library, and has saved you a seat in the front row with your name on it.",
    "options": [
        {
            "label": "Go and listen closely",
            "description": "Sit up straight. No sweets.",
            "critical_success": "Her last poem is about a reader who tried. She gives you the only copy, signed.",
            "success": "A beautiful evening. You come away thoughtful.",
            "mild_success": "Lovely, though the chair is hard.",
            "mild_failure": "Your stomach rumbles through her sad poem about someone who died.",
            "failure": "You clap at a pause that wasn't the end.",
            "critical_failure": "You sneeze on the Poet Laureate.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Ask the first question",
            "description": "Break the silence bravely.",
            "critical_success": "Your question is so good that she talks for an hour and asks to hear your own work.",
            "success": "A thoughtful answer and a warm smile.",
            "mild_success": "She answers a slightly different question.",
            "mild_failure": "You ask about the dog.",
            "failure": "Your question is longer than the poem.",
            "critical_failure": "She writes your question down. That can't be good.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Bring her a blank card",
            "description": "Say nothing, safely.",
            "critical_success": "She stares at it, deeply moved, and says it's the finest card she has ever had. A hamper follows.",
            "success": "She laughs and pins it to her reading stand.",
            "mild_success": "She accepts it with one raised eyebrow.",
            "mild_failure": "She turns it over, looking for more.",
            "failure": "She takes the blankness personally.",
            "critical_failure": "She starts making up a poem called 'On the Blank' right there, out loud.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15},
            "conduct": "kind",
        },
    ],
}
