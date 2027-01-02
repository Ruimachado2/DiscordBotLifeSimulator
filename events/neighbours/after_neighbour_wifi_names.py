# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_wifi_names [neighbours/wifi_names.py]: knock_and_say_hello on a loss (in 2 to 8 days)
# May book:
#   then_neighbour_wifi_names [neighbours/then_neighbour_wifi_names.py]: reply_by_network_name on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_wifi_names, when "knock_and_say_hello" went badly.

EVENT = {
    "id": "after_neighbour_wifi_names",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_wifi_names",
        "option": "knock_and_say_hello",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Knock Knock",
    "description": "Going round to knock about the Wi-Fi names **did not go well**. This morning a new network has appeared on your list: COME ON THEN, KNOCKER.",
    "options": [
        {
            "label": "Leave soup on their step",
            "description": "A peace offering with a lid.",
            "critical_success": "They adore it, confess everything and rename the network BEST NEIGHBOUR EVER. You are invited to supper.",
            "success": "The bowl comes back washed, and the names turn friendly.",
            "mild_success": "The network is now called NEEDS SALT.",
            "mild_failure": "The soup sits there till it grows a skin.",
            "failure": "A fox drinks it and they rename the network NICE TRY.",
            "critical_failure": "They trip over it, and you're sent the bill for their slippers.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Reply by network name",
            "description": "Use their own weapon.",
            "critical_success": "Your reply is so clever that they surrender and post a fiver through the door as tribute.",
            "success": "A direct hit. Silence follows.",
            "mild_success": "They reply the same way, and you quite enjoy it.",
            "mild_failure": "Your best reply is too long to fit.",
            "failure": "They reply in rhyme. You cannot rhyme.",
            "critical_failure": "Your router stops working, and a new one is not cheap.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hide your networks list",
            "description": "What you can't see can't call you Knocker.",
            "critical_success": "Out of the war at last, you sleep well and start taking a nice evening walk.",
            "success": "A calm week. Your router blinks softly.",
            "mild_success": "You only peek twice.",
            "mild_failure": "You peek hourly.",
            "failure": "A note arrives: STOP IGNORING OUR WI-FI.",
            "critical_failure": "They start using the recycling bin lids as billboards.",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
