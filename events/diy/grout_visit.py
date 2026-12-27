# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   diy_late_sander [diy/late_sander.py]: ask_nicely on a win (in 3 to 9 days)
# --- End of story links ---

# Follows getting the sander back from Mr Grout by asking nicely.

EVENT = {
    "id": "diy_grout_visit",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Mr Grout Calls Round",
    "description": "Mr Grout of Sawdust Lane, lately of the overdue sander, is on your step in his best cardigan. He has brought a flask and a list of things of yours that might want sanding.",
    "after": {
        "event": "diy_late_sander",
        "option": "ask_nicely",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "options": [
        {
            "label": "Let him sand something",
            "description": "He looks so hopeful.",
            "critical_success": "He turns your old table into a thing of glory, and a dealer buys it before the dust settles.",
            "success": "A silky smooth door. He goes home glowing.",
            "mild_success": "He sands one side of one thing, perfectly.",
            "mild_failure": "He sands through the paint you liked.",
            "failure": "Your door is now too small for the frame.",
            "critical_failure": "He sands until there is no table. You're replacing it.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Just give him tea",
            "conduct": "kind",
            "description": "It's the visit he's after.",
            "critical_success": "It's the nicest afternoon either of you has had in months. He leaves you his second-best chisel and a standing invitation.",
            "success": "A good long natter. He leaves happy.",
            "mild_success": "He talks about grain for an hour.",
            "mild_failure": "He talks about grain until supper.",
            "failure": "He stays for supper and asks about breakfast.",
            "critical_failure": "He has moved a chair and a small lathe into your hall.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Introduce him to the tool library",
            "description": "Make him their problem, kindly.",
            "critical_success": "He's taken on at once and runs the place so happily that they send you a thank-you hamper.",
            "success": "He signs the big book with a flourish. A new man.",
            "mild_success": "They give him a trial morning.",
            "mild_failure": "The woman on the desk remembers him.",
            "failure": "He's turned away and blames you.",
            "critical_failure": "He borrows every sander they own, in your name.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
    ],
}
