# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_jumper_returns [charity_shop/jumper_returns.py]: hand_it_all_in on a win (in 2 days)
# --- End of story links ---

# The Bag by the Door

EVENT = {
    "id": "thrift_donation_bag",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Bag by the Door",
    "description": "There's a bag of things for the charity shop that has been by the door so long it's practically furniture. Your favourite old jumper, the current one, is eyeing it nervously.",
    "options": [
        {
            "label": "Hand it all in",
            "description": "Jumper and everything. Be ruthless.",
            "critical_success": "The volunteer finds the jumper is a rare 1970s knit and insists you take a share of what it fetches. You walk home weightless.",
            "success": "Bag, jumper and all. You feel about a stone lighter.",
            "mild_success": "You hand it over, jumper included, with only one long look back.",
            "mild_failure": "The bag splits on the pavement and you chase a jumper down the high street in front of everyone.",
            "failure": "They won't take it. 'We've got standards,' she says, holding your jumper by one corner.",
            "critical_failure": "The bag bursts open on the counter and something in it is still damp.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "checks": {"stress": -1},
            "money_gained": {"critical_success": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_jumper_returns",
                                "option": "buy_it_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "In goes the bag, and the jumper with it, the one you bought back. The volunteer says 'oh, this one again'.",
                }
            ],
        },
        {
            "label": "Sort it one more time",
            "description": "Just to be sure.",
            "critical_success": "In a pocket you find a fat roll of forgotten notes. The bag can wait for ever.",
            "success": "You rescue two excellent things and feel very wise.",
            "mild_success": "You keep most of it and donate a single sock.",
            "mild_failure": "An hour later it's all over the floor and you're trying on a cape.",
            "failure": "You add more to the bag. It is now two bags.",
            "critical_failure": "You fall asleep in the pile and miss the day entirely.",
            "effects": {"happiness": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Give the jumper a proper send-off",
            "description": "A few words by the door.",
            "critical_success": "Your speech is so moving that the jumper is framed in the shop window as a local treasure, and you glow for a week.",
            "success": "A dignified farewell. You're ready to let go.",
            "mild_success": "You get through it with only a small wobble.",
            "mild_failure": "A passer-by asks who died.",
            "failure": "You can't finish. You and the jumper go back indoors together.",
            "critical_failure": "Your neighbours film the whole thing and set it to a sad violin.",
            "effects": {"happiness": "+S"},
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_jumper_returns",
                                "option": "buy_it_back",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've given it away and bought it back once already. This time, you both know, it's for good.",
                    "failure": "You can't finish. After what it cost to get it back, you and the jumper go indoors together.",
                }
            ],
            "critical_failure_effects": {"social": -25, "happiness": -20},
        },
    ],
}
