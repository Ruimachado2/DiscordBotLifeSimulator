# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_goose_inspection [allotments/goose_inspection.py]: hide_in_the_shed on a win (in 2 to 8 days)
# --- End of story links ---

# Follows allot_goose_inspection, when "hide_in_the_shed" went well.

EVENT = {
    "id": "after_allot_goose_inspection_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "allot_goose_inspection",
        "option": "hide_in_the_shed",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Inspection Report",
    "description": "Hiding in the shed saw off the goose inspection. A report has now been pushed under the shed door, giving your plot **a mysterious grade** and asking for a signature.",
    "options": [
        {
            "label": "Sign it politely",
            "description": "Use your best handwriting",
            "critical_success": "The geese love your curly writing. Your plot never has to be checked again, with honours.",
            "success": "Signed and collected without a single hiss.",
            "mild_success": "They accept it, after a long look at your signature.",
            "mild_failure": "Your pen blots on the official seal.",
            "failure": "You sign in the box meant for the goose in charge. This is noticed.",
            "critical_failure": "You sign it 'the cabbage'. They believe you, and come to collect.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "critical_success": {"geese": "+1"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
                "critical_failure": {"geese": "-1"},
            },
        },
        {
            "label": "Appeal the grade",
            "description": "Those cabbages deserved better",
            "critical_success": "Your appeal is upheld. A goose salutes your sprouts.",
            "success": "The grade goes up by a feather.",
            "mild_success": "They'll consider it, at a time of their choosing.",
            "mild_failure": "The grade goes down.",
            "failure": "Forty geese arrive to hear the appeal and trample the beans.",
            "critical_failure": "Your plot is regraded as 'bread store', and they act on it.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Leave it under a stone",
            "description": "You never saw it",
            "critical_success": "The wind takes it straight to someone who loves paperwork. You never hear of it again.",
            "success": "Nobody follows it up. Bliss.",
            "mild_success": "Only one goose comes to ask, and accepts a shrug.",
            "mild_failure": "A second copy appears in your shoe.",
            "failure": "A goose waits by the shed all afternoon, holding a pen.",
            "critical_failure": "The geese take your shed door until you pay what they want.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
