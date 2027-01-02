# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_overnight_celebrity [internet_fame/after_net_overnight_celebrity.py]: take_up_birdwatching on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_overnight_celebrity, when "take_up_birdwatching" went well.

EVENT = {
    "id": "then_net_overnight_celebrity",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_overnight_celebrity",
        "option": "take_up_birdwatching",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Hide at Dawn",
    "description": "Birdwatching has been doing you good. Now the little bird club wants you to **help them count birds at sunrise** out on the marsh.",
    "options": [
        {
            "label": "Count with care",
            "description": "Notebook and patience",
            "critical_success": "Your count is flawless, you spot the bird of the season and you have never felt so peaceful.",
            "success": "A lovely cold morning and an honest tally.",
            "mild_success": "You count most of them, twice.",
            "mild_failure": "They all take off at once.",
            "failure": "You count one decoy duck forty times.",
            "critical_failure": "You drop the club's telescope in the mud and pay for it.",
            "effects": {"intelligence": "+S", "stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Make the bacon rolls",
            "description": "Feed the watchers",
            "critical_success": "Your rolls become famous in the club, and they collect so much money for you that you're well ahead.",
            "success": "Warm rolls, warm thanks and new friends.",
            "mild_success": "They're good, if a bit crispy.",
            "mild_failure": "The smell attracts every gull in the county.",
            "failure": "You forget the rolls and bring only brown sauce.",
            "critical_failure": "The stove sets light to the hide's one bench.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Wander off on your own",
            "description": "Follow something feathery",
            "critical_success": "You walk for miles, feel wonderful and see a sunrise worth all the followers in the world.",
            "success": "A long, happy walk.",
            "mild_success": "A pleasant stroll, wet at the ankles.",
            "mild_failure": "You follow a crisp packet.",
            "failure": "You sink to the knees and leave a boot behind.",
            "critical_failure": "You are lost till teatime and the club sends a search party.",
            "effects": {"fitness": "+M", "stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"failure": "-S"},
        },
    ],
}
