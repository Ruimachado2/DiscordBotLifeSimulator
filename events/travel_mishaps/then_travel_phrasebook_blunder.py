# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_travel_phrasebook_blunder [travel_mishaps/after_travel_phrasebook_blunder.py]: act_it_out_for_your_friends on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_travel_phrasebook_blunder, when "act_it_out_for_your_friends" went well.

EVENT = {
    "id": "then_travel_phrasebook_blunder",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_travel_phrasebook_blunder",
        "option": "act_it_out_for_your_friends",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Spotted: A Talent",
    "description": "**Your retelling of the restaurant mime got laughs**, and word has reached the local theatre club. Their mime has twisted an ankle and the show opens at the weekend.",
    "options": [
        {
            "label": "Take the part",
            "description": "Man in a Glass Box",
            "critical_success": "Everyone stands and cheers. The local paper calls you a new star and you get a share of the ticket money.",
            "success": "You find the walls of the box beautifully.",
            "mild_success": "You find three walls.",
            "mild_failure": "You get trapped for real behind some scenery.",
            "failure": "You talk. In a mime.",
            "critical_failure": "You lean on the invisible wall and fall into the real orchestra.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Teach the backup actor",
            "key": "coach_the_understudy",
            "description": "Share your gift",
            "critical_success": "Your pupil is a triumph and thanks you from the stage, and you've made a friend for life.",
            "success": "They get the chicken just right.",
            "mild_success": "They get the chicken, lose the box.",
            "mild_failure": "You demonstrate so much that they give up and watch.",
            "failure": "Your notes are all arm waving.",
            "critical_failure": "The backup actor twists the other ankle copying you.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Sell the programmes",
            "description": "Stay safely in the foyer",
            "critical_success": "You sell every one, keep the tips and watch from the best seat in the house.",
            "success": "A tidy foyer and a free show.",
            "mild_success": "You sell most and miss the first act.",
            "mild_failure": "You give the wrong change both ways.",
            "failure": "You mime the price and nobody understands.",
            "critical_failure": "The cash tin goes missing and you make up the difference.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
