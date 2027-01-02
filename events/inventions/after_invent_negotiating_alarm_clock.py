# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   invent_negotiating_alarm_clock [inventions/negotiating_alarm_clock.py]: offer_it_a_better_deal_in_writing on a win (in 2 to 8 days)
# May book:
#   then_invent_negotiating_alarm_clock [inventions/then_invent_negotiating_alarm_clock.py]: negotiate_with_the_kettle on a win (in 2 to 8 days)
# --- End of story links ---

# Follows invent_negotiating_alarm_clock, when "offer_it_a_better_deal_in_writing" went well.

EVENT = {
    "id": "after_invent_negotiating_alarm_clock",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "invent_negotiating_alarm_clock",
        "option": "offer_it_a_better_deal_in_writing",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Kettle Wants a Contract",
    "description": "You put a deal to your bargaining alarm clock in writing. The kettle has clearly heard about it, and has slid **a list of demands** across the worktop.",
    "options": [
        {
            "label": "Negotiate with the kettle",
            "description": "You've done it before.",
            "critical_success": "You strike a splendid deal and every cup from now on is perfect.",
            "success": "A fair deal: you clean it, and it boils quickly.",
            "mild_success": "Agreed, apart from a clause on weekends.",
            "mild_failure": "The talks go cold, and so does the tea.",
            "failure": "You concede a daily compliment.",
            "critical_failure": "It boils dry in protest and you need a new element.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"appliances": "+2"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-2"},
            },
        },
        {
            "label": "Get the clock to represent you",
            "description": "It owes you.",
            "critical_success": "The clock is magnificent. The kettle signs at once and you get to sleep late as well.",
            "success": "A neat result, settled while you slept.",
            "mild_success": "They agree terms, mostly in their own favour.",
            "mild_failure": "They talk all night and keep you awake.",
            "failure": "The clock changes sides.",
            "critical_failure": "The toaster, fridge and clock form a union, with you as the only member of management.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"success": {"appliances": "+1"}, "critical_failure": {"appliances": "-1"}},
        },
        {
            "label": "Refuse to recognise it",
            "description": "Kettles are for boiling.",
            "critical_success": "It backs down at once, thoroughly impressed by your firmness.",
            "success": "It sulks briefly, then boils as usual.",
            "mild_success": "It boils, very slowly.",
            "mild_failure": "It gives you lukewarm water for a day.",
            "failure": "It whistles whenever you sit down.",
            "critical_failure": "Every machine in the kitchen stops working.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"failure": {"appliances": "-1"}, "critical_failure": {"appliances": "-2"}},
        },
    ],
}
