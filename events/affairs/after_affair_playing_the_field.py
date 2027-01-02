# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_playing_the_field [affairs/playing_the_field.py]: delete_the_apps on a win (in 2 to 8 days)
# --- End of story links ---

# Follows affair_playing_the_field, when "delete_the_apps" went well.

EVENT = {
    "id": "after_affair_playing_the_field",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "affair_playing_the_field",
        "option": "delete_the_apps",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": "single"},
    "title": "Are You Sure You've Gone?",
    "description": "You deleted the dating apps and, in the end, stayed deleted. This morning a **hand-delivered letter** arrives from one of them. It says 'We noticed you've been happy lately. Is everything all right?'",
    "options": [
        {
            "label": "Write a proper goodbye",
            "description": "Closure for you and an app.",
            "critical_success": "Your letter is so moving that the company sends you a voucher and promises never to write again.",
            "success": "You say thank you and farewell. It feels very grown up.",
            "mild_success": "You get an automatic reply, but you meant what you said.",
            "mild_failure": "They treat it as feedback and send a questionnaire with forty pages.",
            "failure": "They use your letter in an advert. Without the ending.",
            "critical_failure": "Your letter counts as joining again. Your phone has not stopped.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Take up a hobby",
            "description": "Something with no profile picture.",
            "critical_success": "You're a natural at pottery, and a woman at the class buys your first bowl for real money.",
            "success": "You find a class on Wednesdays and love every lumpy minute.",
            "mild_success": "The hobby's all right. The biscuits are better.",
            "mild_failure": "You glue your fingers together.",
            "failure": "Everyone at the class is on the app and wants to talk about it.",
            "critical_failure": "The kiln explodes. It was mostly your bowl.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ring a friend instead",
            "description": "The old-fashioned way to find company.",
            "critical_success": "You talk until the battery dies and arrange a day out that you'll remember for years.",
            "success": "A long chat, lots of laughing, no dating form to fill in.",
            "mild_success": "They can only spare ten minutes, but it's a good ten.",
            "mild_failure": "They want to set you up with their dentist.",
            "failure": "They've just downloaded all three apps and want tips.",
            "critical_failure": "You ring the app's helpline by mistake and they're thrilled to have you back.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
