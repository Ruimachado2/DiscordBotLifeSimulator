# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fair_helter_skelter [funfair/after_fair_helter_skelter.py]: coach_the_others on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_fair_helter_skelter, when "coach_the_others" went well.

EVENT = {
    "id": "then_fair_helter_skelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fair_helter_skelter",
        "option": "coach_the_others",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Helter-Skelter Academy",
    "description": "Your **coaching at the helter-skelter** got nervous people down it, and the fairground man has had a think. He has nailed a sign to the foot of the slide with your name on it: LESSONS, WITH CERTIFICATE.",
    "options": [
        {
            "label": "Run the academy",
            "description": "Teach the art of the mat.",
            "critical_success": "Your first class graduates without a single squeak, and the takings are split very much your way.",
            "success": "A happy class and a tidy share of the takings.",
            "mild_success": "They all get down, in various positions.",
            "mild_failure": "One pupil wants their money back because the mat rubbed.",
            "failure": "Your demonstration goes sideways in front of the whole class.",
            "critical_failure": "A pupil shoots off the end into the hoopla stall and you're paying for the goldfish bowls.",
            "effects": {"social": "+M", "money": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S", "success": "+S"},
            "money_lost": {"mild_failure": "-S", "critical_failure": -120},
        },
        {
            "label": "Design the certificate",
            "description": "The paperwork is the fun part.",
            "critical_success": "It's so handsome that other fairs order it, seal and ribbon and all.",
            "success": "A fine certificate with a tiny gold mat on it.",
            "mild_success": "Good, although 'skelter' is spelt two ways.",
            "mild_failure": "The printer makes it very small.",
            "failure": "You award one to the wrong child, who won't give it back.",
            "critical_failure": "The ink runs in the drizzle and forty graduates queue to complain.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask him to take your name off",
            "description": "You were only helping.",
            "critical_success": "He is so sorry to lose you that he gives you a free ride pass for life.",
            "success": "He paints it out with good grace.",
            "mild_success": "He paints out most of it.",
            "mild_failure": "He turns the sign over and your name shows through.",
            "failure": "People keep turning up and asking when lessons start.",
            "critical_failure": "He puts up a new sign saying you chickened out.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
    ],
}
