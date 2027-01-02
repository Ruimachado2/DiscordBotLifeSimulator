# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_ghost_loyalty_card [supernatural/after_super_ghost_loyalty_card.py]: apologise_with_proper_shortbread on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_ghost_loyalty_card, when "apologise_with_proper_shortbread" went well.

EVENT = {
    "id": "then_super_ghost_loyalty_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_ghost_loyalty_card",
        "option": "apologise_with_proper_shortbread",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Table for Two",
    "description": "**Your shortbread went down well with the loyalty card ghost.** When you pop into the coffee shop, there's a little RESERVED sign on the corner table, two cups, and a chair pulled out for you.",
    "options": [
        {
            "label": "Sit down and chat",
            "description": "To thin air, politely",
            "critical_success": "It's the best listener you've ever had. You leave lighter, and find your card has filled itself up.",
            "success": "A lovely half hour. The other cup slowly empties.",
            "mild_success": "Pleasant, though you do all the talking.",
            "mild_failure": "The other customers stare as you laugh at nothing.",
            "failure": "You ask how it died. That's a very rude question.",
            "critical_failure": "You argue about milk, and it tips the sugar all over the room.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Share your stamps",
            "description": "It can't get them itself",
            "critical_success": "It's so touched that the till rings open and the barista, amazed, finds it owes you a month of coffee.",
            "success": "Stamp by stamp, it's happy and the shop is warm.",
            "mild_success": "It takes two stamps and you keep the rest.",
            "mild_failure": "The stamps vanish and nobody can say where.",
            "failure": "You stamp the wrong card and it's somebody else's ghost.",
            "critical_failure": "The barista thinks you're forging stamps.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Ask for a takeaway",
            "description": "Not today, thank you",
            "critical_success": "The barista hands you a cup marked 'Another time, then' with a free pastry and a sigh that smells of vanilla.",
            "success": "It understands. The chair slides back.",
            "mild_success": "The chair stays out, hopefully.",
            "mild_failure": "Your coffee is stone cold by the door.",
            "failure": "The lid won't stay on.",
            "critical_failure": "The ghost follows the cup home and rattles your mugs all evening.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
