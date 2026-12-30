# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_vending_machine_feud [work/vending_machine_feud.py]: organise_an_office_boycott on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows work_vending_machine_feud, when "organise_an_office_boycott" went badly.

EVENT = {
    "id": "after_work_vending_machine_feud",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_vending_machine_feud",
        "option": "organise_an_office_boycott",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "The Machine Follows Up",
    "description": "**Your failed boycott** was not forgotten by at least one party. The vending machine at the bus station lights up as you pass and its little screen says: 'YOU.'",
    "options": [
        {
            "label": "Make your peace",
            "description": "Offer a coin and an apology.",
            "critical_success": "It's so moved that it pays out its entire coin tray at your feet.",
            "success": "Down drops a bag of crisps. Truce.",
            "mild_success": "It takes the coin and allows you half a mint.",
            "mild_failure": "It takes the coin.",
            "failure": "It gives you raisins, one at a time.",
            "critical_failure": "It swallows your coin and your sleeve, and the last bus leaves without you.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-M",
            },
            "standing": {
                "critical_success": {"appliances": "+1"},
                "success": {"appliances": "+1"},
                "critical_failure": {"appliances": "-1"},
            },
        },
        {
            "label": "Stare it down",
            "description": "You're not afraid of a cupboard with a light.",
            "critical_success": "The screen flickers, says 'SORRY' and refunds years of lost change.",
            "success": "It blinks first.",
            "mild_success": "You both look away at once.",
            "mild_failure": "It can do this all night.",
            "failure": "A queue forms and takes its side.",
            "critical_failure": "It starts a siren, and a man from the council fines you for bothering it.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"appliances": "-1"}, "critical_failure": {"appliances": "-1"}},
        },
        {
            "label": "Buy from the kiosk instead",
            "description": "Loudly, where it can see.",
            "critical_success": "The kiosk man is so pleased that you get a free pasty and a winning scratch card.",
            "success": "A warm snack and a clear conscience.",
            "mild_success": "It costs a bit more.",
            "mild_failure": "The kiosk has only raisins.",
            "failure": "The kiosk man is loyal to the machine.",
            "critical_failure": "The machine rolls a can into your ankle and the kiosk charges you for the dent.",
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
    ],
}
