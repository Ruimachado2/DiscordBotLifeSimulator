# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_goose_inspector [public_transport/goose_inspector.py]: hide_in_the_toilet on a loss (in 4 to 10 days)
# --- End of story links ---

# This Inspector Has Heard of You

EVENT = {
    "id": "bus_goose_memory",
    "faction": "geese",
    "after": {
        "event": "bus_goose_inspector",
        "option": "hide_in_the_toilet",
        "outcome": "loss",
        "in_days": [4, 10],
    },
    "once": True,
    "title": "This Inspector Has Heard of You",
    "description": "The bus has a new inspector: a different goose in a peaked cap. It takes one look at you, opens a small notebook and turns to a page with a drawing on it.\n\nThe drawing is you, going into a toilet.",
    "options": [
        {
            "label": "Show your ticket before it asks",
            "description": "Today's. You checked twice.",
            "critical_success": "The goose tears the drawing out, hands it to you as a souvenir and calls the matter closed.",
            "success": "Ticket checked, face checked, drawing crossed through. You're free.",
            "mild_success": "It accepts the ticket but keeps the drawing.",
            "mild_failure": "It holds the ticket up to the light for eleven stops.",
            "failure": "It finds a crumb on the ticket and rules it defaced.",
            "critical_failure": "The ticket is for tomorrow. The goose draws a second picture.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "difficulty": "easy",
        },
        {
            "label": "Pay the old penalty",
            "description": "Clear your name.",
            "critical_success": "The goose is so moved it gives half of it back and salutes you in front of the whole top deck.",
            "success": "Paid and stamped. The page with your face is ceremonially eaten.",
            "mild_success": "It takes the money and counts it very slowly, twice.",
            "mild_failure": "It adds interest, calculated in honks.",
            "failure": "It takes the money and says that was for a different matter.",
            "critical_failure": "It takes the money, your gloves and a promise to reflect.",
            "effects": {"stress": "-S", "social": "+S", "money": "-S"},
        },
        {
            "label": "Claim to be your own cousin",
            "description": "Same face, very different person.",
            "critical_success": "It believes every word, apologises to you and asks you to pass on a warning to that other one.",
            "success": "A long stare, a long pause, and it turns the page.",
            "mild_success": "It half believes you and watches you all the way to your stop.",
            "mild_failure": "It asks your cousin's name. You say your own.",
            "failure": "It asks to see you both together.",
            "critical_failure": "The drawing is updated, with the word LIAR and a very good likeness.",
            "effects": {"happiness": "+M"},
            "difficulty": "hard",
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
    ],
}
