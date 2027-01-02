# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_wifi_names [neighbours/wifi_names.py]: knock_and_say_hello on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_wifi_names, when "knock_and_say_hello" went well.

EVENT = {
    "id": "after_neighbour_wifi_names_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_wifi_names",
        "option": "knock_and_say_hello",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Guess Who's Cooking",
    "description": "You **knocked and said hello** over the Wi-Fi business, and it cleared the air. Now a note arrives inviting you round to supper, signed with their network name.",
    "options": [
        {
            "label": "Bring soup",
            "description": "It's what you're known for",
            "critical_success": "Your soup is a triumph. They rename the Wi-Fi 'BEST SOUP ON THE ROAD' and you gain a second home.",
            "success": "A warm evening, two bowls each and plenty of laughter.",
            "mild_success": "The soup is fine. The silences are long but friendly.",
            "mild_failure": "You slurp, and remember they can hear everything.",
            "failure": "You spill it on their internet box.",
            "critical_failure": "It gives everyone a funny tummy and the Wi-Fi name is not repeatable.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "kind",
            "money_lost": {"failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}, "success": {"neighbours": "+1"}},
        },
        {
            "label": "Bring the blender",
            "description": "Talk about the blender problem",
            "critical_success": "They howl with laughter, you make smoothies all night and the whole road hears the fun.",
            "success": "The joke works, and nobody minds the blender any more.",
            "mild_success": "They laugh, then ask you not to switch it on.",
            "mild_failure": "You switch it on to show them. Too long.",
            "failure": "The lid comes off and their wall turns strawberry.",
            "critical_failure": "You redecorate their kitchen in beetroot and pay for it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Send a polite no",
            "description": "Keep it at hello",
            "critical_success": "They leave a casserole on your step anyway, with a free password.",
            "success": "A kind note, and they take it well. You're still good neighbours.",
            "mild_success": "They understand, a little sadly.",
            "mild_failure": "The Wi-Fi becomes 'TOO BUSY FOR US'.",
            "failure": "They hear your spoon scraping through the wall.",
            "critical_failure": "The whole street can read the new network name, and it has your house number.",
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
    ],
}
