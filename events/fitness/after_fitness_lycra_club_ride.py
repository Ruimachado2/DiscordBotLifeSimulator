# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_lycra_club_ride [fitness/lycra_club_ride.py]: join_the_main_group on a loss (in 2 to 8 days)
# May book:
#   then_fitness_lycra_club_ride [fitness/then_fitness_lycra_club_ride.py]: train_in_secret_first on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_lycra_club_ride, when "join_the_main_group" went badly.

EVENT = {
    "id": "after_fitness_lycra_club_ride",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_lycra_club_ride",
        "option": "join_the_main_group",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Second Chance on Sunday",
    "description": "Your Sunday with the **main group** of the cycling club did not go your way. Big Keith has sent a kind message, which is the worst sort: 'Fancy another go? We'll be gentle.'",
    "options": [
        {
            "label": "Train in secret first",
            "description": "Surprise them all.",
            "critical_success": "You arrive transformed and lead them up the final hill. Keith has to sit down.",
            "success": "You keep up all day. The club is properly impressed.",
            "mild_success": "You hang on at the back until the café, which is where it counts.",
            "mild_failure": "You tire yourself out training and yawn all Sunday.",
            "failure": "Your secret training is spotted by Keith, who gives advice for two hours.",
            "critical_failure": "You overdo it and watch Sunday from the sofa with your feet up.",
            "effects": {"fitness": "+M", "stress": "+S"},
            "failure_effects": {"health": -15},
            "checks": {"fitness": 1},
        },
        {
            "label": "Offer to drive the snacks",
            "description": "Support, on foot.",
            "critical_success": "Your flapjacks are so good that the club puts you in charge of snacks, with a title.",
            "success": "You meet them at every lay-by and are adored.",
            "mild_success": "You catch them at one lay-by, which was the right one.",
            "mild_failure": "You walk to the wrong lay-by.",
            "failure": "You eat most of the flapjacks while waiting.",
            "critical_failure": "A dog gets the whole tin and Keith rides thirty miles hungry. He mentions it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Give up cycling for good",
            "description": "Know yourself.",
            "critical_success": "You reply with great dignity and Keith sends a jersey anyway, to show no hard feelings.",
            "success": "A polite no. You feel free.",
            "mild_success": "Keith says the door is always open. He means the garage door.",
            "mild_failure": "He sends photos of cafés to change your mind.",
            "failure": "The whole club rides past ringing their bells every Sunday.",
            "critical_failure": "Keith arrives in full lycra to talk it through, for the entire afternoon.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
