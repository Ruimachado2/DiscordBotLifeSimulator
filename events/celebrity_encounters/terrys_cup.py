# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_footballer_car_boot [celebrity_encounters/footballer_car_boot.py]: haggle_for_the_cup on a win (in 3 to 10 days)
# --- End of story links ---

# The Cup Goes Visiting

EVENT = {
    "id": "celeb_terrys_cup",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "Terry Would Like to See the Cup",
    "description": "Terry 'Tank' Ogilvie is at the door in a tie, with flowers. They are not for you. He has come to see how his cup is getting on.",
    "followup_only": True,
    "after": {
        "event": "celeb_footballer_car_boot",
        "option": "haggle_for_the_cup",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "options": [
        {
            "label": "Fill it with soup for him",
            "description": "Like the old days.",
            "critical_success": "Terry drinks from it and becomes, for ten minutes, twenty-four again. He leaves you his winner's medal to keep it company.",
            "success": "He cries into the soup, happily, and tells the knee goal again.",
            "mild_success": "He says the soup is fine and the cup looks thin.",
            "mild_failure": "The handle comes off in his hand.",
            "failure": "The cup leaks, and has since 1979.",
            "critical_failure": "Soup all over his tie. It was the cup final tie.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let him take it home",
            "description": "He misses it.",
            "critical_success": "He is so moved that his wife sends a cheque to thank you for making him bearable.",
            "success": "He carries it away like a newborn. You feel very good about yourself.",
            "mild_success": "He takes it, and brings it back when his wife sees.",
            "mild_failure": "His wife is on the pavement. The cup is not coming in her house.",
            "failure": "He drops it on the path.",
            "critical_failure": "His wife makes you take the rest of the loft as well.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Sell him a visit",
            "conduct": "selfish",
            "description": "Fifty pence a look.",
            "critical_success": "He pays it gladly and tells all his old team. They queue.",
            "success": "He pays, and stays for a second look.",
            "mild_success": "He bargains you down to thirty pence.",
            "mild_failure": "He says you've changed.",
            "failure": "He bursts into noisy sobs and his wife appears from the car.",
            "critical_failure": "The local paper prints your photo under the words 'Fan Made To Pay To See His Own Cup'.",
            "checks": {"social": 1},
            "effects": {"money": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
