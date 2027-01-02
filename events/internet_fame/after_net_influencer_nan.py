# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_influencer_nan [internet_fame/influencer_nan.py]: start_a_rival_account on a loss (in 2 to 8 days)
# May book:
#   then_net_influencer_nan [internet_fame/then_net_influencer_nan.py]: take_the_lesson on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_influencer_nan, when "start_a_rival_account" went badly.

EVENT = {
    "id": "after_net_influencer_nan",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_influencer_nan",
        "option": "start_a_rival_account",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "Nan Offers Lessons",
    "description": "Your rival video account did not take off the way you hoped. Nan has noticed, and has kindly offered you **a lesson in how it's done**.",
    "options": [
        {
            "label": "Take the lesson",
            "description": "Swallow your pride.",
            "critical_success": "Under her eye your next video is a sensation, and she is bursting with pride.",
            "success": "You learn a lot and gain a fair few followers.",
            "mild_success": "You learn the lighting and nothing else.",
            "mild_failure": "She mostly wants you to hold the lamp.",
            "failure": "The leaf blower gets involved.",
            "critical_failure": "She films the lesson, and you are now famous as the hopeless one.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Insist you've got this",
            "description": "One more video, your way.",
            "critical_success": "It's brilliant, entirely yours and Nan has to ask you how you did it.",
            "success": "A good hit. You feel a bit prouder.",
            "mild_success": "A few more views than usual.",
            "mild_failure": "The only comment is Nan's: 'Oh, love.'",
            "failure": "You filmed the whole thing with your thumb over the lens.",
            "critical_failure": "Your account is taken down for reasons involving a custard pie.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Close the account",
            "description": "Stop with your head held high.",
            "critical_success": "You feel so free that you take up a real hobby and love every minute.",
            "success": "What a relief. You can just enjoy cat videos again.",
            "mild_success": "Gone, though you still think in captions.",
            "mild_failure": "Your few followers want to know why.",
            "failure": "Nan makes a farewell video for you, with sad music.",
            "critical_failure": "Nan takes over your account name and does better with it by teatime.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
