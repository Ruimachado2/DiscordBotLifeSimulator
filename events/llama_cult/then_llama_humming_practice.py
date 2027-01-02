# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_llama_humming_practice [llama_cult/after_llama_humming_practice.py]: challenge_them_to_a_lid_off on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_llama_humming_practice, when "challenge_them_to_a_lid_off" went well.

EVENT = {
    "id": "then_llama_humming_practice",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_llama_humming_practice",
        "option": "challenge_them_to_a_lid_off",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Rematch of the Lids",
    "description": "You held your own against the robes with a pair of saucepan lids. The town has heard, and **they want a rematch** at the village hall with tickets.",
    "options": [
        {
            "label": "Play the big match",
            "key": "play_the_headline_bout",
            "description": "Polish your lids",
            "critical_success": "Your final crash lifts the roof, the crowd roars and your share of the tickets is splendid.",
            "success": "An exciting win and a fair share of the money.",
            "mild_success": "It's a draw, and you get a small share of the ticket money.",
            "mild_failure": "The sound in the hall does not help you.",
            "failure": "You drop a lid and chase it under the stage.",
            "critical_failure": "You crash straight through the hall's window.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Form a band together",
            "description": "Lids and hum, united",
            "critical_success": "The sound is heavenly, and even the neighbours ask for an encore.",
            "success": "A surprisingly lovely noise.",
            "mild_success": "It works in short bursts.",
            "mild_failure": "You keep coming in early.",
            "failure": "They vote you out for showing off.",
            "critical_failure": "The hall empties, and the caretaker makes you pay for upsetting him.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Referee it instead",
            "description": "Put your lids away",
            "critical_success": "Your judging is so fair that both halves of town shake your hand and share their cake.",
            "success": "A clean contest and a happy crowd.",
            "mild_success": "It's a draw, and only one side grumbles.",
            "mild_failure": "Nobody can hear your whistle.",
            "failure": "You are caught tapping your foot for the robes.",
            "critical_failure": "Both sides turn on you with lids.",
            "effects": {"social": "+S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
        },
    ],
}
