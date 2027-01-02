# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_deckchair_ambush [freak_accidents/after_freak_deckchair_ambush.py]: write_back_sternly on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_deckchair_ambush, when "write_back_sternly" went badly.

EVENT = {
    "id": "then_freak_deckchair_ambush",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_deckchair_ambush",
        "option": "write_back_sternly",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Exhibit A",
    "description": "Your **stern letter to the Guild of Seaside Seating** did not go your way. They have now put it in a glass case in their little museum on the promenade, with a card underneath. People are reading it.",
    "options": [
        {
            "label": "Go and ask for it back",
            "description": "Politely this time.",
            "critical_success": "The man who runs the museum is so charmed that he hands it over with a voucher for free seating all summer.",
            "success": "They wrap it in striped tissue and give it back.",
            "mild_success": "They give you a copy and keep the original.",
            "mild_failure": "You must queue behind a school trip who have just read it aloud.",
            "failure": "They say it belongs to the nation now.",
            "critical_failure": "You lean on the case, it tips, and you're charged for the glass.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Charge people to meet the author",
            "description": "If you can't beat them.",
            "critical_success": "There's a queue round the bandstand and you go home with heavy pockets.",
            "success": "A few coins and several signed napkins.",
            "mild_success": "One person pays, and wants to argue.",
            "mild_failure": "Nobody believes it's you.",
            "failure": "A man with strong opinions about deckchairs holds you there for an hour.",
            "critical_failure": "The Guild arrives in their full smart jackets and fines you for selling things on the seafront.",
            "effects": {"money": "+S", "social": "+S"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write an even sterner one",
            "description": "They can't get them all in the case.",
            "critical_success": "It is such a brilliant letter that they give up, take down the case and send a hamper.",
            "success": "They agree with one point out of nine, in striped ink.",
            "mild_success": "They reply 'noted', and for once stop there.",
            "mild_failure": "It goes in the case next to the first.",
            "failure": "They answer with a whole booklet, covered in shiny plastic.",
            "critical_failure": "They open a second room, named after you.",
            "effects": {"happiness": "+M", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
    ],
}
