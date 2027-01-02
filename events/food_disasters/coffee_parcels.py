# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_one_coffee_too_many [food_disasters/one_coffee_too_many.py]: have_a_twelfth_for_science on a loss (next day)
# --- End of story links ---

# Follows a failed twelfth coffee (one_coffee_too_many).

EVENT = {
    "id": "food_coffee_parcels",
    "title": "What You Did at 4am",
    "description": "The doorbell rings. It's a delivery driver with forty rubber ducks, a unicycle and a signed contract to host this year's Festival of Spoons. All three have your signature on them, very large.",
    "followup_only": True,
    "options": [
        {
            "label": "Send it all back",
            "description": "With a short, sorry note.",
            "critical_success": "The company refunds you twice by mistake and lets you keep a duck.",
            "success": "Everything goes back, no questions asked.",
            "mild_success": "The ducks and the unicycle go back. You're still hosting a small spoon event.",
            "mild_failure": "They take back the ducks but not the unicycle. It costs you postage and pride.",
            "failure": "Returns are not accepted on ducks. You pay for the lot.",
            "critical_failure": "You post the wrong box and send away your own kettle and best shoes. The ducks remain.",
            "effects": {"stress": "-S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": -150},
        },
        {
            "label": "Host the Festival of Spoons",
            "description": "You signed. A promise is a promise.",
            "critical_success": "Hundreds come. There's a brass band, a spoon the size of a canoe and your face on a tea towel.",
            "success": "It's a lovely day. People bring their best spoons and go home happy.",
            "mild_success": "Nine people come, but they're very keen.",
            "mild_failure": "It rains. You stand in a field holding a ladle.",
            "failure": "A fork turns up. There is a big argument.",
            "critical_failure": "The spoon people and the fork people meet at last, on your lawn. Nobody will speak of it, but everybody blames you.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Learn the unicycle",
            "description": "It's here now.",
            "critical_success": "You're a natural. You juggle ducks on it, and a small crowd throws coins.",
            "success": "By sunset you can ride to the shop and back.",
            "mild_success": "You can go forwards. Stopping is for another day.",
            "mild_failure": "You spend the afternoon hugging a lamp post.",
            "failure": "You fall off so often that the neighbours bring out chairs.",
            "critical_failure": "You set off down the hill and only stop when the garden centre does it for you. They send a bill.",
            "difficulty": "hard",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
