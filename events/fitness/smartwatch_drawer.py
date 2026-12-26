# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_bossy_smartwatch [fitness/bossy_smartwatch.py]: put_it_in_a_drawer on mild success or high success (in 8 to 20 days)
# --- End of story links ---

EVENT = {
    "id": "fitness_smartwatch_drawer",
    "title": "It Has Been Counting",
    "description": "The talking fitness watch you shut in a drawer is still in there, still counting. This morning it reached a very large number and cleared its throat.\n\n'I have been thinking,' it says, through the wood, 'about us.'",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "fitness_bossy_smartwatch",
        "option": "put_it_in_a_drawer",
        "outcome": ["success", "mild_success"],
        "in_days": [8, 20],
    },
    "options": [
        {
            "label": "Let it out and start again",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "It has had weeks to plan. You're doing lunges at dawn before you can shut the drawer.",
            "failure": "It comes out exactly as bossy as it went in, only more so.",
            "mild_failure": "It agrees to be gentle, and manages until lunch.",
            "mild_success": "It suggests a short walk, politely. You're both trying.",
            "success": "It has mellowed. It sets a kind target and says it missed you.",
            "critical_success": "It is a changed watch. It tells you to sit down and have a rest, you've earned it.",
        },
        {
            "label": "Talk to it through the drawer",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "You talk until three. It now knows everything and brings it up during sit-ups.",
            "failure": "It only wants to discuss your resting heart rate.",
            "mild_failure": "It asks why the drawer. You don't have a good answer.",
            "mild_success": "You agree it can have the drawer open an inch.",
            "success": "A surprisingly honest chat. It admits thirty thousand steps was a lot.",
            "critical_success": "You sort everything out. It takes up counting the neighbour's cat instead.",
        },
        {
            "label": "Take the battery out",
            "checks": {"fitness": 1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "critical_failure": "There is no battery. There was never a battery.",
            "failure": "It clamps to your wrist and will not be removed until you have jogged.",
            "mild_failure": "It hides at the back behind the takeaway menus.",
            "mild_success": "The counting stops, apart from one faint 'two'.",
            "success": "Silence. The drawer is just a drawer again.",
            "critical_success": "It thanks you, says it needed the rest and goes quietly to sleep.",
        },
        {
            "label": "Put a second drawer's worth of socks on it",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "It counts the socks, finds an odd number and will not let it go.",
            "failure": "The socks only make it shout.",
            "mild_failure": "You can still hear it, woollier now.",
            "mild_success": "Muffled enough to live with.",
            "success": "Perfectly muffled. You may never open that drawer again.",
            "critical_success": "It likes the socks. It has never been so comfortable.",
        },
    ],
}
