# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_seagull_chip_heist [freak_accidents/after_freak_seagull_chip_heist.py]: trade_for_the_lot on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_seagull_chip_heist, when "trade_for_the_lot" went badly.

EVENT = {
    "id": "then_freak_seagull_chip_heist",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_seagull_chip_heist",
        "option": "trade_for_the_lot",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Returns Policy",
    "description": "Your **last trade with the gull** left you the loser. It seems to know it did well. It has landed on your windowsill and, looking very important, is offering you a refund of its choosing.",
    "options": [
        {
            "label": "Accept the refund",
            "description": "See what it has brought.",
            "critical_success": "It drops a gold ring at your feet. The owner is traced and rewards you with a very generous sum.",
            "success": "A perfectly good umbrella. Now you are even.",
            "mild_success": "Half a packet of mints, unopened.",
            "mild_failure": "It's a single sock, wet.",
            "failure": "It's a crab, very much awake.",
            "critical_failure": "It's a parking ticket, and somehow it has your name on it now.",
            "critical_success_effects": {"money": 300},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Argue for something better",
            "key": "haggle_for_better",
            "description": "Don't be pushed about.",
            "critical_success": "You drive such a hard bargain that it returns with a banknote and a new respect for you.",
            "success": "It throws in a pair of sunglasses.",
            "mild_success": "You get a slightly better sock.",
            "mild_failure": "It screams its final offer for some minutes.",
            "failure": "It takes back the refund and your biscuit.",
            "critical_failure": "It calls in three colleagues and they strip your washing line.",
            "effects": {"intelligence": "+S", "social": "+S", "money": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Shut the window",
            "description": "Business is closed.",
            "critical_success": "It bows its head, leaves a pearl-coloured button and never cheats you again.",
            "success": "It takes the hint and flaps away.",
            "mild_success": "It taps on the glass for a while, then gives up.",
            "mild_failure": "It moves to the next window.",
            "failure": "It leaves a big white mess all over the window.",
            "critical_failure": "It gets in through the bathroom instead and eats your tea.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15},
        },
    ],
}
