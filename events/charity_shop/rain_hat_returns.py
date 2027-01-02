# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_haggler [charity_shop/haggler.py]: out_haggle_her on a win (in 3 to 9 days)
# May book:
#   thrift_spaniel_ear [charity_shop/spaniel_ear.py]: haggle_her_down_again on high success (in 3 to 9 days)
# --- End of story links ---

# Follows out-haggling the woman in the rain hat.

EVENT = {
    "id": "thrift_rain_hat_returns",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_haggler",
        "option": "out_haggle_her",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "once": True,
    "title": "The Rain Hat Returns",
    "description": "The woman in the plastic rain hat is back with her flask. This time she's selling. It's a china dog with one ear, and she says it will be worth money one day.",
    "options": [
        {
            "label": "Argue her price down again",
            "key": "haggle_her_down_again",
            "description": "She's been practising.",
            "critical_success": "You get it for a penny and it turns out to be rare. A dealer takes it off you the same day.",
            "success": "You get it for a fair price and she shakes your hand.",
            "mild_success": "Nobody wins. You now own half a china dog that you don't really want.",
            "mild_failure": "You pay what she asked, plus a bit for the flask.",
            "failure": "You end up paying twice the price on the label and thanking her.",
            "critical_failure": "You buy the spaniel, the flask and the rain hat.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1, "social": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Let her win this one",
            "description": "Kindness, not commerce.",
            "critical_success": "She sees what you're doing, gets tearful and gives you the china dog for free.",
            "success": "She's thrilled. You've made her week.",
            "mild_success": "She's pleased but suspicious.",
            "mild_failure": "She doesn't want your pity and doubles the price.",
            "failure": "She calls you soft in front of customers.",
            "critical_failure": "She tells the whole town, and a queue forms with one-eared dogs.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say the shop isn't buying",
            "description": "It's a charity. People give.",
            "critical_success": "She considers this, donates the spaniel and a tin of biscuits.",
            "success": "She sniffs and packs up her flask.",
            "mild_success": "She leaves the spaniel 'to think about'.",
            "mild_failure": "She sits down to wait until it is buying.",
            "failure": "She leaves it on your foot.",
            "critical_failure": "She argues until closing and you miss your tea.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
