# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_lifter_melon_show [cast/lifter_melon_show.py]: learn_the_melon_trick on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# A devoted Bernadette shows her favourite the melon trick.

EVENT = {
    "id": "cast_lifter_passing_the_elbow",
    "title": "The Melon Trick",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["item_gym"], "cast": {"lifter": {"min": 3}}},
    "description": "{lifter} leads you into the store cupboard, where a single melon sits on a velvet cushion.\n\n'I don't show just anybody,' she says, rolling up her cardigan sleeves. 'But you've been good to me.'",
    "options": [
        {
            "label": "Learn the melon trick",
            "description": "It's all in the elbows.",
            "critical_success": "The melon bursts on your first go. {lifter} sobs openly. There has not been a natural like you in years.",
            "success": "A firm squeeze, a mighty crack. She hugs you, pips and all.",
            "mild_success": "A small split appears. She says it took her a decade to get that far.",
            "mild_failure": "The melon shoots out and escapes under a bench.",
            "failure": "You bruise both elbows. She ices them with great tenderness.",
            "critical_failure": "The melon wins. You can't bend your arms properly for days.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+L", "happiness": "+L"},
            "failure_effects": {"health": -20},
            "sets": {"cast": {"lifter": "+1"}},
        },
        {
            "label": "Hear how she started",
            "description": "Put the kettle on.",
            "critical_success": "Her story is so good that you leave ready to begin anything. She says you're the best listener she has had.",
            "success": "A long, warm afternoon. You go home feeling that there is plenty of time.",
            "mild_success": "You hear the first half, up to the bus.",
            "mild_failure": "You nod off at the good bit.",
            "failure": "You check the clock once too often and she stops.",
            "critical_failure": "You ask if it will take much longer. She puts the photos away.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"lifter": "+1"}},
            "failure_sets": {"cast": {"lifter": "-1"}},
        },
        {
            "label": "Ask for her recovery tips",
            "description": "Stretches, soup and sense.",
            "critical_success": "You follow every word and feel better than you have in years.",
            "success": "Her stretches are a marvel. Something that always twinged has stopped.",
            "mild_success": "The soup, at least, is excellent.",
            "mild_failure": "You get the stretches in the wrong order.",
            "failure": "You overdo it and seize up like a garden gate.",
            "critical_failure": "You get stuck in the third stretch until closing time.",
            "checks": {"intelligence": 1},
            "effects": {"health": "+L"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Cheer her on instead",
            "description": "Some things are best watched.",
            "critical_success": "Spurred on, she does it with two melons at once and dedicates them both to you.",
            "success": "A clean crack. You applaud until your hands hurt and share the pieces.",
            "mild_success": "She does it, a bit shyly. It's lovely melon.",
            "mild_failure": "You cheer too early and put her off.",
            "failure": "You get an eyeful of melon and have to sit down.",
            "critical_failure": "A flying chunk of rind catches you on the nose. She is beside herself.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
        },
    ],
}
