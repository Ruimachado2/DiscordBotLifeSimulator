# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_car_park_ticket [dating_disasters/car_park_ticket.py]: speak_calmly_to_the_intercom on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_car_park_ticket, when "speak_calmly_to_the_intercom" went well.

EVENT = {
    "id": "after_date_car_park_ticket",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_car_park_ticket",
        "option": "speak_calmly_to_the_intercom",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "The Voice at the Barrier",
    "description": "Your calm chat with the car park intercom got that barrier up. Now a text from an unknown number reads: **'It's the voice from the car park. Nobody's ever been that nice. Can we talk?'**",
    "options": [
        {
            "label": "Listen",
            "description": "Everyone needs somebody.",
            "critical_success": "A long, lovely chat. The voice cheers up, and arranges free parking for you for life, with a refund for past visits.",
            "success": "You listen, you say the right things, and you both feel better.",
            "mild_success": "It's mostly about ticket rolls, but you were kind.",
            "mild_failure": "It's three hours, and now your neck hurts.",
            "failure": "The voice rings every night now.",
            "critical_failure": "The voice has fallen for you, and every barrier in town stays down until you reply.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask for a favour",
            "description": "It's good to have friends at the car park.",
            "critical_success": "The voice wipes every parking charge you've ever had and sends the money back.",
            "success": "One free day's parking, whenever you like.",
            "mild_success": "You get a voucher for level four.",
            "mild_failure": "The voice is hurt that you only want it for its barrier.",
            "failure": "It's all been recorded for training purposes, and played to a manager.",
            "critical_failure": "A lost ticket fee arrives by post, with interest.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Suggest a hobby",
            "description": "Something that isn't a box.",
            "critical_success": "It joins a choir, gets a solo and invites you to the front row with a hamper.",
            "success": "It takes up knitting and is much happier.",
            "mild_success": "It takes up humming, down the intercom.",
            "mild_failure": "It takes up golf and wants a partner at dawn.",
            "failure": "It's upset. What's wrong with barriers?",
            "critical_failure": "It takes up drumming, using the barrier, on your next visit.",
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
