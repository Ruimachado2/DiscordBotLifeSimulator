# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_friend_fitness_convert [friends/after_friend_fitness_convert.py]: run_it_with_them_instead on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_friend_fitness_convert, when "run_it_with_them_instead" went well.

EVENT = {
    "id": "then_friend_fitness_convert",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_friend_fitness_convert",
        "option": "run_it_with_them_instead",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Team of Two",
    "description": "Since you **put on your trainers and ran with them**, your running friend has been glowing. They have now appeared at your door with two matching vests and an entry form for a relay race. The team name is already printed.",
    "options": [
        {
            "label": "Wear the vest",
            "description": "You've started, so why stop?",
            "critical_success": "You run the leg of your life and the pair of you win a hamper and a very small cup.",
            "success": "A happy, sweaty morning as a team.",
            "mild_success": "You finish in the middle, still speaking to each other.",
            "mild_failure": "The vest rubs in places you can't mention.",
            "failure": "You drop the relay stick in a hedge.",
            "critical_failure": "You pull something on the first bend and they carry on alone, looking back.",
            "effects": {"fitness": "+M", "happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Offer to be coach",
            "description": "Stopwatch, whistle, no running.",
            "critical_success": "Your pep talk is so good that they find a second runner and dedicate the win to you.",
            "success": "You shout the times and they love it.",
            "mild_success": "Your timing is roughly right.",
            "mild_failure": "You start the watch ten minutes late.",
            "failure": "You cheer the wrong vest all morning.",
            "critical_failure": "You send them the wrong way round and the team is thrown out of the race.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Change the team name first",
            "description": "You can't run as that.",
            "critical_success": "Your new name is so good that a local shop sponsors you on the spot.",
            "success": "They love it. Spirits are high.",
            "mild_success": "You settle on a compromise nobody likes much.",
            "mild_failure": "The vests are already paid for, and they look hurt.",
            "failure": "You argue about it right up to the starting line.",
            "critical_failure": "The new name is misprinted as something very rude about feet.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
