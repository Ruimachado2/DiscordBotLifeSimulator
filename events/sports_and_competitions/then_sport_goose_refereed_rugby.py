# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_sport_goose_refereed_rugby [sports_and_competitions/after_sport_goose_refereed_rugby.py]: resign_from_rugby_on_the_spot on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_sport_goose_refereed_rugby, when "resign_from_rugby_on_the_spot" went well.

EVENT = {
    "id": "then_sport_goose_refereed_rugby",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_sport_goose_refereed_rugby",
        "option": "resign_from_rugby_on_the_spot",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "An Offer From the Shed",
    "description": "Your **resignation from rugby was accepted**, more or less. The goose referee, it turns out, thinks you'd make a fine touch judge (a referee's helper), and has sent round a very small flag, tied up with a bootlace.",
    "options": [
        {
            "label": "Take up the flag",
            "description": "No tackling involved",
            "critical_success": "Your flag work is so neat that the goose bows, and the club pays your match expenses and a lot extra.",
            "success": "A dry afternoon waving at things. Bliss.",
            "mild_success": "You're right about half the time, which is plenty.",
            "mild_failure": "You wave at a passer-by and play stops.",
            "failure": "You give a decision against the goose's side.",
            "critical_failure": "The wind takes the flag, you chase it across the pitch and trip the captain.",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "standing": {"critical_success": {"geese": "+1"}},
        },
        {
            "label": "Send the flag back",
            "description": "Retired means retired",
            "critical_success": "The goose is so impressed that you've made up your mind that it sends a goose-down scarf, which you don't ask about.",
            "success": "It takes back the flag and accepts your answer with one short honk.",
            "mild_success": "It takes the flag, and looks at you for some time.",
            "mild_failure": "The flag is back on your step by morning.",
            "failure": "Forty geese stand at the end of the road, saying nothing.",
            "critical_failure": "The goose takes it as an insult and you're followed to the shops by honking.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Offer to do oranges",
            "description": "A half-time sort of hero",
            "critical_success": "Your orange quarters are the talk of the league and both teams give money to thank you.",
            "success": "Everyone's refreshed and nobody hits you.",
            "mild_success": "The oranges go down well, though you're asked about socks.",
            "mild_failure": "You brought satsumas. There is a discussion.",
            "failure": "The goose eats every slice before half-time.",
            "critical_failure": "You drop the tray and everyone plays the match slipping on orange peel.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
