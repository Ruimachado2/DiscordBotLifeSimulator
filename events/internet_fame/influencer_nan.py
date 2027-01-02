# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_influencer_nan [internet_fame/after_net_influencer_nan.py]: start_a_rival_account on a loss (in 2 to 8 days)
#   after_net_influencer_nan_well [internet_fame/after_net_influencer_nan_well.py]: start_a_rival_account on a win (in 2 to 8 days)
# --- End of story links ---

# Nan Has Gone Viral

EVENT = {
    "id": "net_influencer_nan",
    "stages": ["teen", "young_adult"],
    "title": "Nan Has Gone Viral",
    "description": (
        "You helped your nan set up a video account so she could watch "
        "cat videos. Two weeks later she has 3 million followers, a "
        "catchphrase ('Well I never, did I?') and a manager.\n\n"
        "She wants you in her next video. She's sent you a script. It involves a leaf blower."
    ),
    "options": [
        {
            "label": "Star in Nan's video",
            "description": "Family first. Leaf blower second.",
            "critical_success": "The video breaks every record. You and Nan are booked for a Christmas TV special with a very fat fee, and she buys you a gold-plated leaf blower out of her merch money.",
            "success": "You and Nan are a hit. 'Well I never, did I?' is printed on mugs. You get a cut.",
            "mild_success": "Decent views, though the comments all say 'we want just Nan'.",
            "mild_failure": "You get your line wrong six times. Nan replaces you with a cardboard cut-out halfway through filming.",
            "failure": "The leaf blower takes off with you holding it. Nan doesn't stop filming. Nan never stops filming.",
            "critical_failure": "The video is about you being the 'disappointing grandchild'. It's her most popular ever. She won't take it down.",
            "checks": {"social": 1},
            "critical_success_effects": {"money": 800},
            "effects": {"social": "+M", "money": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "You wear the costume Nan knitted. Three million people ask for the pattern. You get a cut of that too.",
                    "failure": "The leaf blower takes off with you and unravels Nan's costume, live. Nan never stops filming.",
                },
            ],
            "critical_failure_effects": {"happiness": -30},
        },
        {
            "label": "Become Nan's manager",
            "description": "That other manager is clearly a cheat.",
            "critical_success": "You negotiate Nan a deal with a biscuit company. She calls you the 'clever one' in front of the whole family. Bliss.",
            "success": "You sort out her contracts and take a fair cut. Nan's happy. You're quite rich, and it turns into a regular job.",
            "mild_success": "Some money comes in, but Nan insists on paying you in boiled sweets as well.",
            "mild_failure": "Nan fires you after you suggest she post less about her bunions.",
            "failure": "The old manager sues. Nan sides with him. Christmas will be awkward.",
            "critical_failure": "Nan launches a video series about 'managing the manager'. It's about you. It's not kind.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "stress": "+XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"income": "+1"},
        },
        {
            "label": "Start a rival account",
            "description": "How hard can it be?",
            "critical_success": "Your account takes off and you and Nan make a famous video together. The family is now very big online.",
            "success": "You get a decent following. Nan sends a supportive comment: 'Well I never, did I?'",
            "mild_success": "A few thousand followers, most of them Nan's fans asking where she is.",
            "mild_failure": "Twelve followers. One is Nan, using a fake account to leave helpful tips.",
            "failure": "Nan makes a video about you copying her. Old people all over the country turn against you.",
            "critical_failure": "Nan's fans flood your account with photos of bowls of soup. You don't know why. It doesn't stop.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"happiness": -15},
        },
        {
            "label": "Stay out of it",
            "description": "Let Nan have her moment.",
            "critical_success": "Nan dedicates her millionth-follower video to you, 'for not getting in the way'. You've never been so moved.",
            "success": "You let Nan be a star and enjoy her success from the sofa.",
            "mild_success": "Fine, though people keep stopping you in the street to ask about Nan.",
            "mild_failure": "Nan mentions you in a video anyway: 'the one who wouldn't help'.",
            "failure": "Nan's fans find your house. They want a selfie with her bins.",
            "critical_failure": "Nan's fans camp in your garden for a week singing her catchphrase.",
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
