# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_broken_translator [alien_abduction/broken_translator.py]: reply_in_the_shipping_forecast on high failure (in 2 to 8 days)
# May book:
#   alien_zog_gale [alien_abduction/zog_gale.py]: take_the_job_seriously on a big win (in 5 to 14 days)
# --- End of story links ---

# Sea Area Zog

EVENT = {
    "id": "alien_sea_area",
    "title": "Sea Area Zog",
    "description": "Two officials in raincoats are at the door. When you talked about the sea weather with the aliens, you agreed to something. You are now in charge of Sea Area Zog.",
    "after": {
        "event": "alien_broken_translator",
        "option": "reply_in_the_shipping_forecast",
        "outcome": "failure",
        "in_days": [
            2,
            8,
        ],
    },
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "options": [
        {
            "label": "Take the job seriously",
            "description": "Buy a sailor's rain hat.",
            "critical_success": "Your first forecast for Zog is so accurate that they pay you a season's wages in advance.",
            "success": "You read it out at one in the morning and three galaxies sleep better.",
            "mild_success": "You get the wind right and the sea wrong.",
            "mild_failure": "You don't know where Zog is, and it shows.",
            "failure": "You forecast calm. It was not calm. There are letters.",
            "critical_failure": "A fleet of very small boats arrives to complain, and your lawn suffers.",
            "money_gained": {"critical_success": "+L"},
            "money_lost": {
                "critical_failure": "-S",
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Hand it back",
            "description": "Politely, like a weather report.",
            "critical_success": "'Zog. Losing its identity.' They bow, deeply moved, and leave you a barometer.",
            "success": "They take it back with a small stamp.",
            "mild_success": "They take back half of Zog.",
            "mild_failure": "You accidentally agree to a second area.",
            "failure": "They won't have it back without a form nobody has.",
            "critical_failure": "You've now agreed to be coastguard.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Pretend to be out",
            "conduct": "shifty",
            "description": "Lie on the hall floor.",
            "critical_success": "They leave the raincoat on the step. It's very good quality.",
            "success": "They leave a card and go.",
            "mild_success": "They go, but keep ringing when the sea comes in.",
            "mild_failure": "They can see your feet.",
            "failure": "They post the whole sea area through the letterbox. The mat is ruined.",
            "critical_failure": "They wait. They're sailors. They're good at it.",
            "money_lost": {"failure": "-XS"},
            "difficulty": "easy",
            "effects": {
                "happiness": "+XS",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
