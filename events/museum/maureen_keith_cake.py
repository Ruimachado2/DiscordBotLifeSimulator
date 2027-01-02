# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   mus_rota_war [museum/rota_war.py]: broker_a_peace on a win (in 5 to 12 days)
# --- End of story links ---

# Maureen and Keith Bake

EVENT = {
    "id": "mus_maureen_keith_cake",
    "title": "Maureen and Keith Bake",
    "description": "To thank you for organising who works when, Maureen and Keith have each baked you a cake. Separately. Both are waiting by the till to see which you try first.",
    "after": {
        "event": "mus_rota_war",
        "option": "broker_a_peace",
        "outcome": "win",
        "in_days": [5, 12],
    },
    "once": True,
    "options": [
        {
            "label": "Eat both at once",
            "description": "One in each hand.",
            "critical_success": "Sponge and fruit cake together turn out to be a marvel. They agree to open a tea room.",
            "success": "Fair and filling. Both bakers are satisfied.",
            "mild_success": "You manage it, with crumbs on the exhibits.",
            "mild_failure": "Each asks which hand went up first.",
            "failure": "You choke on a cherry and only one of them helps.",
            "critical_failure": "You spray both cakes over the Roman sandal.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Judge them properly",
            "description": "Marks out of ten.",
            "critical_success": "Your judging is so wise that they frame the scorecard between them.",
            "success": "A dead heat, delivered with a straight face.",
            "mild_success": "A dead heat that neither quite believes.",
            "mild_failure": "You give one an eight and the other a 'lovely'.",
            "failure": "They tear up the work timetable because of what you said about the icing.",
            "critical_failure": "Both cakes are thrown. Neither at the other.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "difficulty": "hard",
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Say you're off sugar",
            "description": "A noble sacrifice.",
            "critical_success": "They're so worried about you that they bond over soup recipes, for ever.",
            "success": "Both cakes go to the school trip. Everyone wins.",
            "mild_success": "They believe you, until you're seen with a bun.",
            "mild_failure": "They offer to bake again, with less sugar, each.",
            "failure": "Keith takes it personally.",
            "critical_failure": "You're seen eating a doughnut in the car park by both of them.",
            "effects": {"stress": "-XS"},
            "difficulty": "easy",
        },
    ],
}
