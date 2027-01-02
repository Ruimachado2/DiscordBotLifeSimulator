# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_washing_line_bungee [daredevils/washing_line_bungee.py]: take_the_socks_back_to_their_owners on a win (in 2 to 8 days)
# May book:
#   then_dare_washing_line_bungee [daredevils/then_dare_washing_line_bungee.py]: put_up_a_no_socks_sign on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_washing_line_bungee, when "take_the_socks_back_to_their_owners" went well.

EVENT = {
    "id": "after_dare_washing_line_bungee",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_washing_line_bungee",
        "option": "take_the_socks_back_to_their_owners",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Sock Finder",
    "description": "You took the **socks** from that washing line back to their owners, and word has spread. People now leave odd socks on your doorstep with notes. Today there are sixty.",
    "options": [
        {
            "label": "Match every last one",
            "description": "A great sorting.",
            "critical_success": "All sixty are paired and delivered. The street throws you a small party with socks hung up like flags.",
            "success": "You reunite nearly all of them and receive a great many biscuits.",
            "mild_success": "You pair most and give the rest to a puppet maker.",
            "mild_failure": "You end up with thirty pairs that nearly match.",
            "failure": "You muddle two households' socks and both take it badly.",
            "critical_failure": "The pile turns out to include somebody's clean laundry, which was not lost at all.",
            "effects": {"happiness": "+M", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {
                "success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
                "failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Charge a penny a sock",
            "description": "A lost property business.",
            "critical_success": "The penny service is very popular and someone tips you a pound for a lucky one.",
            "success": "Sixty socks, a jar of coins. A tidy afternoon.",
            "mild_success": "Some people pay. Some say they never liked that sock.",
            "mild_failure": "Nobody pays, and now you own sixty socks.",
            "failure": "The street says you're getting rich from their socks.",
            "critical_failure": "You wash them all first and flood the floor.",
            "effects": {"money": "+S"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Put up a no socks sign",
            "description": "Close the service.",
            "critical_success": "The sign works at once. Someone even says thank you for your past sock work.",
            "success": "The socks stop. Peace returns.",
            "mild_success": "Most people stop. One leaves a sock under the sign.",
            "mild_failure": "People now leave gloves.",
            "failure": "The sign is taken down and worn as a sock.",
            "critical_failure": "You return to find a mountain of socks and a sign of their own: WE BELIEVE IN YOU.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
