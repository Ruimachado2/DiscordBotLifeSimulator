# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_face_scanner [work/face_scanner.py]: report_it_to_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_face_scanner, when "report_it_to_it" went well.

EVENT = {
    "id": "after_work_face_scanner",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_face_scanner",
        "option": "report_it_to_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Your Phone Has Heard",
    "description": "You **reported the face scanner** and got the door sorted. Whatever was wrong seems to have gone somewhere else: your phone now unlocks with a cheery 'Morning, Gerald!' and shows you somebody's spreadsheets.",
    "options": [
        {
            "label": "Answer as Gerald",
            "description": "See what Gerald gets up to.",
            "critical_success": "Gerald has a tax rebate due, and he's so grateful you spotted it that you get a share.",
            "success": "Gerald's day is restful. You enjoy it enormously.",
            "mild_success": "Gerald has mostly reminders about bins.",
            "mild_failure": "Gerald owes somebody a lasagne.",
            "failure": "Gerald's dentist rings, and you go.",
            "critical_failure": "You agree to run Gerald's quiz night, his raffle and his debts.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Track him down and warn him",
            "description": "The decent thing.",
            "critical_success": "He's overjoyed, buys you lunch and gives you a voucher. A friend for life.",
            "success": "He thanks you warmly and changes everything.",
            "mild_success": "He's pleased, though he says your name as if he doesn't believe it.",
            "mild_failure": "He thinks you're a scam.",
            "failure": "You read him something he didn't know you'd read.",
            "critical_failure": "He reports you to IT, who decide you're the one with the fault.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Fix the phone yourself",
            "description": "Buttons, settings and hope.",
            "critical_success": "You solve it so cleverly that the phone people pay you for the tip.",
            "success": "It knows your face again.",
            "mild_success": "It now calls you 'Gerald, probably'.",
            "mild_failure": "You've changed the language to one with very strange letters.",
            "failure": "You wipe your photos and keep his spreadsheets.",
            "critical_failure": "The phone locks for thirty years and you have to buy another.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
