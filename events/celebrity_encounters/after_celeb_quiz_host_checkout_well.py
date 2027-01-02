# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_quiz_host_checkout [celebrity_encounters/quiz_host_checkout.py]: pretend_you_haven_t_heard on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_quiz_host_checkout, when "pretend_you_haven_t_heard" went well.

EVENT = {
    "id": "after_celeb_quiz_host_checkout_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_quiz_host_checkout",
        "option": "pretend_you_haven_t_heard",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Rex Seeks Help",
    "description": "Rex Brannigan can't forget how you stayed completely silent at the till. He stops you by the trolleys: **'How do you do it? Not answering? I can't stop asking.'**",
    "options": [
        {
            "label": "Coach him",
            "description": "A day without question marks",
            "critical_success": "By teatime he's talking without asking anything at all. He pays you nearly as much as the show's top prize.",
            "success": "He lasts an hour. He's thrilled.",
            "mild_success": "He manages, but his eyebrows are still asking.",
            "mild_failure": "He asks if he's doing well, then howls.",
            "failure": "He turns every lesson into a quick quiz.",
            "critical_failure": "He makes you the contestant and fines you for every wrong answer.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+L", "success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Answer him for once",
            "description": "Put him out of his misery",
            "critical_success": "You get twenty in a row. He weeps with happiness and hands over the prize money from his own wallet.",
            "success": "A grand little quiz by the trolleys. You win a voucher.",
            "mild_success": "You get half right. He's satisfied for now.",
            "mild_failure": "You miss the easy one and he tells the car park.",
            "failure": "He won't stop until the shop shuts.",
            "critical_failure": "You bet double or nothing and it's nothing.",
            "effects": {"happiness": "+S", "intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Ignore him again",
            "description": "You've still got it",
            "critical_success": "Your silence is so deep that he finds inner peace in it and sends a thank-you clock from the show.",
            "success": "You walk on. He watches in awe.",
            "mild_success": "You get away, but he shouts 'final answer?' after you.",
            "mild_failure": "He follows you to the bus stop, asking.",
            "failure": "He takes it as a challenge and brings a buzzer to your door.",
            "critical_failure": "He makes a whole TV report called 'The One Who Won't', about you.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
