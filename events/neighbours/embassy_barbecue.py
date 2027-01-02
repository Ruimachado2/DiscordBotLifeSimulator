# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_aliens_win [street_war/war_aliens_win.py]: any option (in 6 to 15 days)
# --- End of story links ---

# After the aliens win: the Embassy at number 9 throws a barbecue.

EVENT = {
    "id": "neighbour_embassy_barbecue",
    "title": "Drinks at the Embassy",
    "conditions": {
        "flags": [
            "war_aliens_won",
        ],
    },
    "after": {
        "event": "war_aliens_win",
        "in_days": [
            6,
            15,
        ],
    },
    "description": "The Embassy of the Planet Grzlx requests the pleasure of your company at a barbecue. The street is also invited, and is standing on the pavement with its arms folded, smelling the sausages.",
    "options": [
        {
            "label": "Attend in your smartest things",
            "description": "Best behaviour.",
            "critical_failure": "You eat the centrepiece. It was the Ambassador's aunt's hat, and she was under it.",
            "failure": "You use the wrong tongs, which on Grzlx is a serious matter.",
            "mild_failure": "You spend the evening explaining what coleslaw is for.",
            "mild_success": "Good sausages, polite talk, home by ten.",
            "success": "Everyone loves you and Znarf introduces you to everyone, twice.",
            "critical_success": "You're given a medal, a doggy bag and a small, discreet bag of space coins.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Take sausages out to the pavement",
            "description": "They're your neighbours too.",
            "critical_failure": "Mr Pemberton takes it as taunting and hurls a sausage back through the Embassy window.",
            "failure": "Nobody will take one. You eat eleven and have to lie down.",
            "mild_failure": "A few hands reach out when they think nobody's looking.",
            "mild_success": "The people in the street eat, not very happily, and each one uncrosses one arm.",
            "success": "By nightfall half of Cherry Close is in the Embassy garden, and they're talking.",
            "critical_success": "Mr Pemberton and the Ambassador swap hats. The street has not been this friendly in years.",
            "checks": {
                "social": 1,
                "happiness": 1,
            },
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "stress": "+S",
                "social": "-S",
            },
        },
        {
            "label": "Stay in with the curtains shut",
            "description": "Not your sort of thing now.",
            "critical_failure": "A beam of light from the Embassy pulls you over there, in your pants, to make a speech.",
            "failure": "The smell gets in anyway and you have crackers for tea.",
            "mild_failure": "You peek. Somebody waves. You drop to the floor.",
            "mild_success": "A quiet night. They leave a foil parcel on the step.",
            "success": "You have the best night's sleep since before the saucer.",
            "critical_success": "The foil parcel on the step turns out to be wrapped in actual platinum.",
            "money_gained": {"critical_success": "+S"},
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
    "once": True,
}
