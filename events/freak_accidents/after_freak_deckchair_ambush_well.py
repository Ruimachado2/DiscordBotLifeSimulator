# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_deckchair_ambush [freak_accidents/deckchair_ambush.py]: return_it_and_demand_a_refund on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_deckchair_ambush, when "return_it_and_demand_a_refund" went well.

EVENT = {
    "id": "after_freak_deckchair_ambush_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_deckchair_ambush",
        "option": "return_it_and_demand_a_refund",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Champion of Refunds",
    "description": "You got money back on that dreadful deckchair, and someone was watching. A small queue of holidaymakers has found you on the promenade, each clutching a grievance and asking you to **get their money back too**.",
    "options": [
        {
            "label": "Take their cases",
            "description": "Fight for the little guy.",
            "critical_success": "Seven refunds in an hour. They carry you to the ice cream van and pay you a finder's fee.",
            "success": "A few victories and some very grateful people.",
            "mild_success": "You win one and draw two.",
            "mild_failure": "The attendant has read up since last time.",
            "failure": "You argue for an hour about a pedalo and lose.",
            "critical_failure": "The attendant bills you for wasting council time.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Charge a consultation fee",
            "description": "Your skills are not free.",
            "critical_success": "You do a roaring trade from a folding table and go home jingling.",
            "success": "A nice little earner for an afternoon.",
            "mild_success": "Two customers, both satisfied.",
            "mild_failure": "They take your advice and leave without paying.",
            "failure": "Your advice fails and they want their fee back, plus extra.",
            "critical_failure": "A warden fines you for trading without a licence.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "checks": {"intelligence": 1},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Say you've retired",
            "description": "Slip off along the beach.",
            "critical_success": "You retire at the top of your game and have a perfect afternoon on a nice flat towel.",
            "success": "A peaceful paddle. Bliss.",
            "mild_success": "They let you go, grumbling.",
            "mild_failure": "They follow you into the sea.",
            "failure": "A man with a windbreak claims you promised.",
            "critical_failure": "The queue grows and trails you all the way home.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
    ],
}
