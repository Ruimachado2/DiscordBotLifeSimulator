# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_haunted_toastie [food_disasters/after_food_haunted_toastie.py]: meet_its_demands on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_haunted_toastie, when "meet_its_demands" went well.

EVENT = {
    "id": "then_food_haunted_toastie",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_haunted_toastie",
        "option": "meet_its_demands",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Anniversary",
    "description": "You and the toastie maker have had a truce since you **accepted its demands**. This morning a slice of toast is waiting by your bed with a single burnt line: IT HAS BEEN SOME DAYS. WHAT ARE WE DOING?",
    "options": [
        {
            "label": "Throw it a party",
            "description": "Cheese of every kind.",
            "critical_success": "It's the party of the season. The toastie maker makes a toastie so perfect that people queue to see it.",
            "success": "Cheese, pickle and a happy little hum all evening.",
            "mild_success": "A small party. It would have liked balloons.",
            "mild_failure": "The wrong cheese is served and there is a chill.",
            "failure": "Your guests talk to the kettle all night. It notices.",
            "critical_failure": "It overheats with feeling and melts a fork onto itself.",
            "effects": {"happiness": "+M", "social": "+M", "stress": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Give it a card",
            "description": "Heartfelt, and wipe clean.",
            "critical_success": "It props the card against its hinge and toasts you a love heart. Breakfast is sorted for ever.",
            "success": "It hums for an hour. A fine choice.",
            "mild_success": "It accepts the card, and asks where the present is.",
            "mild_failure": "It toasts the card.",
            "failure": "It finds your spelling of 'anniversary' and burns the correction into a slice.",
            "critical_failure": "It sends back a second list, twice as long, using your whole loaf.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Renegotiate the truce",
            "description": "A week is a good time to talk about the rules.",
            "critical_success": "You win weekends off and a discount on pickle, and it still adores you.",
            "success": "Sensible new terms, sealed with a sandwich.",
            "mild_success": "One demand is dropped and a smaller one takes its place.",
            "mild_failure": "It takes the talks as a sign you're unhappy.",
            "failure": "It calls in the kettle as its witness.",
            "critical_failure": "The truce collapses and it locks your supper inside itself.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
    ],
}
