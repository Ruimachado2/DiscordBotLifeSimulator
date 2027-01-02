# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hats_seller [top_hats/seller.py]: any option (next day)
# Always books:
#   hats_behaving [top_hats/behaving.py]: any option (next day)
# --- End of story links ---

# Day two: half the street has one.

EVENT = {
    "id": "hats_everyone",
    "title": "Everyone's Having One",
    "once": True,
    "followup_only": True,
    "followup": {"event": "hats_behaving", "in_days": 1},
    "description": "Half the street is in top hats. Hat people are being invited round for drinks. Bare heads are getting looks, and there's a sign in the café: HATS PREFERRED.",
    "options": [
        {
            "label": "Parade yours",
            "description": "Chin up, brim level.",
            "conditions": {"flags": ["hat_on"]},
            "critical_success": "You're declared Best Hat on the Street and given a hamper.",
            "success": "You're invited to three things before lunch.",
            "mild_success": "You're invited to one thing, and it's quite dull.",
            "mild_failure": "Yours is last week's height, apparently.",
            "failure": "It blows off in front of everyone and goes under a van. You get it back, dented.",
            "critical_failure": "You bow and sweep a whole tray of drinks into the hostess. The dry cleaning, the glasses and her shoes are all on you.",
            "critical_failure_effects": {"social": -20},
            "money_lost": {"critical_failure": -100},
            "checks": {"social": 1},
            "effects": {"social": "+L"},
            "failure_effects": {"happiness": "-M"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Buy one after all",
            "description": "They've gone up.",
            "conditions": {"flags": ["-hat_on"]},
            "critical_success": "You get the last good one, and everybody says it was worth the wait.",
            "success": "You've got a hat now. People start saying hello again.",
            "mild_success": "You've just about got a hat, one with a crooked brim.",
            "mild_failure": "All he's got left is a child's size. You wear it.",
            "failure": "It's so obviously new that they laugh. You wear it anyway.",
            "critical_failure": "It's cardboard, and it rains.",
            "checks": {"social": 1},
            "effects": {"money": "-M", "social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "choice_sets": {"flags": ["hat_on"]},
        },
        {
            "label": "Go bare-headed and proud",
            "description": "Somebody has to have a head.",
            "critical_success": "Your hair has never looked so good. Two people take their hats off to look, which is awkward for them.",
            "success": "You walk the length of the street with your hair in the wind. It's rather freeing.",
            "mild_success": "You're stared at, but you cope.",
            "mild_failure": "Nobody at the café will serve you. You go home for a biscuit.",
            "failure": "You're left out of everything, including the raffle.",
            "critical_failure": "A gull that has given up on hats finds your head.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Wear a saucepan",
            "description": "It's a hat if you say it is.",
            "critical_success": "It's a sensation. The café changes its sign to PANS WELCOME.",
            "success": "People can't work out the rules, so they let you in.",
            "mild_success": "One person laughs kindly and gets you a drink.",
            "mild_failure": "The handle gets caught in a door.",
            "failure": "It's stuck. You're at the café with a saucepan on, and not by choice.",
            "critical_failure": "It's stuck, it still had soup in it, and you've nothing to cook tea in.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
