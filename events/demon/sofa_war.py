# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_demon_sofa_war [demon/after_demon_sofa_war.py]: sit_in_the_middle on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Pib and the partner fight over the sofa.

EVENT = {
    "id": "demon_sofa_war",
    "title": "That's My Spot",
    "description": "{partner} and Pib are at opposite ends of the sofa, each holding a cushion. Pib says he's been here longer today. {partner} says that isn't how sofas work. Both look at you.",
    "weight": 3,
    "conditions": {
        "partner": ["dating", "married"],
        "flags": ["demon_haunting"],
    },
    "options": [
        {
            "label": "Take {partner}'s side",
            "description": "Obviously.",
            "critical_failure": "You hesitate first. Neither of them forgives the hesitation.",
            "failure": "Pib fills the sofa with custard.",
            "mild_failure": "{partner} says you didn't sound like you meant it.",
            "mild_success": "Pib retreats to the armchair, muttering.",
            "success": "{partner} smiles widely. Pib is sent to a beanbag.",
            "critical_success": "{partner} has never felt so supported. Pib is so moved he does the washing up.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
        {
            "label": "Sit in the middle",
            "description": "Nobody gets the sofa.",
            "critical_failure": "They unite and tip you off.",
            "failure": "Things are thrown at you from both sides.",
            "mild_failure": "It's extremely uncomfortable for all three of you.",
            "mild_success": "An uneasy truce until bedtime.",
            "success": "You all end up watching a film, quite happily.",
            "critical_success": "You all fall asleep in a heap. It's the nicest evening in ages.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
