# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_escalator_scarf [freak_accidents/escalator_scarf.py]: shout_for_help on a win (in 2 to 8 days)
# May book:
#   then_freak_escalator_scarf [freak_accidents/then_freak_escalator_scarf.py]: pose_for_the_poster on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_escalator_scarf, when "shout_for_help" went well.

EVENT = {
    "id": "after_freak_escalator_scarf",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_escalator_scarf",
        "option": "shout_for_help",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Face of Escalator Safety",
    "description": "You **shouted for help** when the escalator ate your scarf, and help came. The shopping centre now wants you for its safety poster, pulling the very same face.",
    "options": [
        {
            "label": "Pose for the poster",
            "description": "Scream on cue.",
            "critical_success": "Your face is so striking that the poster wins an award and you get a tidy fee.",
            "success": "A fine poster and a modest fee. People recognise you by the lifts.",
            "mild_success": "They use a small version by the toilets.",
            "mild_failure": "They use the take where you were sneezing.",
            "failure": "Your face is printed six feet high with the word DON'T.",
            "critical_failure": "You re-enact it too well and lose your new scarf to the same step.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Get the stop button fixed",
            "description": "Do something useful.",
            "critical_success": "The button is mended within the hour and the manager names it after you.",
            "success": "Your sensible list is acted on. Scarves everywhere are safer.",
            "mild_success": "They mend the sign. It now says 'still sorry'.",
            "mild_failure": "You are passed between five offices.",
            "failure": "You press the button to test it. Forty people stumble.",
            "critical_failure": "You are asked to stop coming in about the escalator.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Ask for a new scarf instead",
            "description": "They owe you.",
            "critical_success": "They present you with a scarf so long and soft it needs a ceremony.",
            "success": "A nice new scarf, with the shop's compliments.",
            "mild_success": "A short scarf. Very safe.",
            "mild_failure": "A voucher for a shop that has closed.",
            "failure": "The manager says the escalator has the original if you want it.",
            "critical_failure": "You argue on the way up and get your sleeve caught at the top.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
