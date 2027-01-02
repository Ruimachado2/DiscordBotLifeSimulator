# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   town_tansley_scarf [townsfolk/vicar_returns.py]: say_follow_your_heart on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The vicar may leave for the llama cult (flag new_vicar).

EVENT = {
    "id": "town_vicar_doubts",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "weight": 12,
    "conditions": {"flags": ["-new_vicar"]},
    "title": "A Crisis In The Vestry",
    "description": "**Reverend Tansley** has a llama leaflet hidden in a hymn book. 'Their scarves are so warm,' says the Reverend. 'Tell me what to do.'",
    "options": [
        {
            "label": "Say follow your heart",
            "description": "And your neck.",
            "critical_success": "The Reverend leaves singing, takes a llama name and presses the church's lucky coin on you. A Reverend Okafor arrives on Monday.",
            "success": "Reverend Tansley goes. The new vicar, Okafor, is brisk and has her own biscuits.",
            "mild_success": "The Reverend goes, looking a bit embarrassed. Okafor takes over.",
            "mild_failure": "The Reverend joins on a trial basis and is back by evensong.",
            "failure": "The congregation hears it was your idea.",
            "critical_failure": "The Reverend goes, and takes your coat.",
            "checks": {"social": 1},
            "sets": {"flags": ["new_vicar"], "rep": {"cult": "+1"}},
            "money_gained": {"critical_success": "+S"},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Talk up the raffle",
            "description": "There's always the raffle.",
            "critical_success": "The Reverend's faith comes back so strongly that the raffle pays for a new roof. You win the hamper.",
            "success": "The Reverend stays, and owes you one.",
            "mild_success": "The Reverend stays for the summer.",
            "mild_failure": "The Reverend asks what the prize is, and is let down.",
            "failure": "The leaflet comes out during the sermon.",
            "critical_failure": "The raffle is rigged, you're told, by you.",
            "checks": {"intelligence": 1},
            "standing": {"success": {"neighbours": "+1"}},
            "money_gained": {"critical_success": "+M"},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Say you only came about the hall",
            "description": "Which you did.",
            "critical_success": "The Reverend lets you have the hall free for ever.",
            "success": "The hall is yours on Thursday.",
            "mild_success": "The hall is yours, without chairs.",
            "mild_failure": "The Reverend talks for three hours first.",
            "failure": "The hall is double booked with the cult.",
            "critical_failure": "You're put on the flower rota for life.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
