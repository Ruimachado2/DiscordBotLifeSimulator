# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_rock_legend_next_door [celebrity_encounters/after_celeb_rock_legend_next_door.py]: calm_his_nerves on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_rock_legend_next_door, when "calm_his_nerves" went well.

EVENT = {
    "id": "then_celeb_rock_legend_next_door",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_rock_legend_next_door",
        "option": "calm_his_nerves",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Comeback Tour",
    "description": "Your **calm words settled Grizzle Thornbury** before the fete. He has decided you're the only person who can be his manager, and wants to talk about a comeback tour of three village halls.",
    "options": [
        {
            "label": "Manage him",
            "description": "Lists, biscuits, strict bedtimes.",
            "critical_success": "Three sold-out halls and not one broken chair. Your share is large and he cries on your shoulder.",
            "success": "A happy little tour and a fair share for you.",
            "mild_success": "Two halls go well.",
            "mild_failure": "He's lost between the second hall and the third.",
            "failure": "He sets fire to the custard creams he asked for backstage.",
            "critical_failure": "The tour van ends up in a ditch, and it's your name on the hire form.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+L"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Carry his equipment",
            "key": "be_his_roadie",
            "description": "Carry things. Stay away from the paperwork.",
            "critical_success": "You're so good that he writes a song about you, and it's lovely.",
            "success": "Healthy work and a good feeling.",
            "mild_success": "You drop one big speaker, gently.",
            "mild_failure": "The bagpipe case is heavier than it looks.",
            "failure": "You put your back out on the first hall.",
            "critical_failure": "The stage collapses and you're underneath it.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Talk him into a quiet retirement",
            "description": "With leaflets about growing vegetables.",
            "critical_success": "He starts growing giant marrows with all his heart and brings you one every week to say thanks.",
            "success": "He's relieved, and says so.",
            "mild_success": "He agrees to retire after one more gig.",
            "mild_failure": "He reads the leaflet as an insult.",
            "failure": "He writes a whole album of angry songs in your kitchen.",
            "critical_failure": "He stops being retired, very loudly, at midnight.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
    ],
}
