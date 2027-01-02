# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_job_bin_whisperer [weird_jobs/after_job_bin_whisperer.py]: give_them_a_good_wash on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_job_bin_whisperer, when "give_them_a_good_wash" went well.

EVENT = {
    "id": "then_job_bin_whisperer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_job_bin_whisperer",
        "option": "give_them_a_good_wash",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Bins Say Thank You",
    "description": "**The Elm Road bins enjoyed their wash.** This morning they're back, lids wagging, with a gift: all the lost things they've been keeping safe for people, and they want you to have first pick.",
    "options": [
        {
            "label": "Give it all back",
            "description": "Door to door",
            "critical_success": "Tearful reunions up and down the street, and one owner presses a very generous reward on you.",
            "success": "Lots of happy people and a spring in your step.",
            "mild_success": "Most things find a home.",
            "mild_failure": "Nobody claims the left shoe.",
            "failure": "You're asked how long you've had it.",
            "critical_failure": "You return a love letter to the wrong house and the street erupts.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "standing": {"success": {"neighbours": "+1"}, "critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Pick something nice",
            "description": "You choose first",
            "critical_success": "Under the lids you find a splendid old radio that a collector pays well for.",
            "success": "A very good umbrella. Yours now.",
            "mild_success": "A decent jigsaw, mostly there.",
            "mild_failure": "The thing you pick smells of bin.",
            "failure": "You choose something the owner is standing right behind.",
            "critical_failure": "You choose a box that turns out to be full of bills, addressed to you.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask them to keep it",
            "description": "No gifts, just friendship",
            "critical_success": "The bins are so moved that they hum all the way home and sweep your path on the way.",
            "success": "They understand. A lid pats your arm.",
            "mild_success": "They leave you one button.",
            "mild_failure": "They look a bit hurt.",
            "failure": "They leave it all on your step anyway.",
            "critical_failure": "They think you don't like them, and refuse to take rubbish from anyone in the street.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
