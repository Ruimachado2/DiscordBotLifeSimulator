# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_vampire_appointment [hairdressers/vampire_appointment.py]: suggest_a_painted_portrait on a big win (in 3 to 10 days)
# --- End of story links ---

# The Sitting

EVENT = {
    "id": "hair_portrait_sitting",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "hair_vampire_appointment",
        "option": "suggest_a_painted_portrait",
        "outcome": ["success", "critical_success"],
        "in_days": [3, 10],
    },
    "title": "The Sitting",
    "description": "The very pale gentleman from the barber's has taken your advice about a portrait. A card in neat brown ink asks you to attend the first sitting, after dark, bringing a steady hand.",
    "options": [
        {
            "label": "Paint him yourself",
            "description": "How hard is a face?",
            "critical_success": "It's the first likeness he has seen of himself in two hundred years. He has to sit down.",
            "success": "He studies it for a long while and says the nose is 'generous but fair'. He pays you.",
            "mild_success": "The face is good. The hands are two small bunches of parsnips.",
            "mild_failure": "He asks, politely, who the potato is.",
            "failure": "The candle goes out and you paint most of the curtain.",
            "critical_failure": "You give him your own face by mistake, and he hangs it where he'll see it every night.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "money": "+S"},
            "sets": {"rep": {"vampires": "+1"}},
            "failure_sets": {"rep": {"vampires": "-1"}},
        },
        {
            "label": "Keep him company while someone else paints",
            "description": "Hold the candle. Make conversation.",
            "critical_success": "You talk till dawn. He says nobody has asked about his childhood since the plague year.",
            "success": "A pleasant, candlelit evening. He sits beautifully.",
            "mild_success": "He enjoys your company, though he keeps turning to talk and ruining the chin.",
            "mild_failure": "You yawn at the best part of a very long anecdote.",
            "failure": "You drip wax on his good cuffs.",
            "critical_failure": "You fall asleep and wake with him watching you, patiently, from very close.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"vampires": "+1"}},
        },
        {
            "label": "Send your apologies",
            "description": "A nice note, in daylight.",
            "critical_success": "He is so charmed by the note that he sends a hamper, with no garlic.",
            "success": "He replies that he quite understands. He has time.",
            "mild_success": "He replies with fourteen pages of understanding.",
            "mild_failure": "He turns up at your window to ask if you got his reply.",
            "failure": "The note gets lost and he waits all night with his best side showing.",
            "critical_failure": "He thinks you're having an argument and joins in, one long letter at a time.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}
