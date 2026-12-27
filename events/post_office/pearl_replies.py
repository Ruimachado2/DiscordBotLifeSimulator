# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_postcard_from_1974 [post_office/postcard_from_1974.py]: write_back on a win (in 3 to 9 days)
# --- End of story links ---

# Pearl Writes Again

EVENT = {
    "id": "post_pearl_replies",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "post_postcard_from_1974",
        "option": "write_back",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "title": "Pearl Writes Again",
    "description": "Another postcard from the seafront, still postmarked 1974. 'Got your letter, how lovely. Alan's hand much better. Sending you something. Pearl.'",
    "options": [
        {
            "label": "Wait for the something",
            "description": "Watch the letterbox like a hawk.",
            "critical_success": "It's a stick of rock with your name through it and a savings book opened in 1974. It has been growing.",
            "success": "A little parcel arrives: humbugs, a shell and a crisp old banknote a shop actually takes.",
            "mild_success": "It's a stick of rock. It's gone soft.",
            "mild_failure": "Nothing comes, and you've stayed in all week.",
            "failure": "It's sand. A great deal of sand.",
            "critical_failure": "It's the donkey's bill for the vet, somehow in your name.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Go to the address",
            "description": "A day at the seaside.",
            "critical_success": "Number 14 is a tea room that's been holding a free table for you since 1974. You have the best day in years.",
            "success": "It's a guest house with a photo on the wall of a woman holding your letter. You leave smiling.",
            "mild_success": "It's an arcade now. You win a small bear.",
            "mild_failure": "It's a car park. It's raining on it.",
            "failure": "A gull takes your chips and the postcard in one go.",
            "critical_failure": "A donkey on the beach looks at you for a long moment, then bites.",
            "effects": {
                "money": "-XS",
                "happiness": "+L",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
            },
        },
        {
            "label": "Send her a warning",
            "description": "Tell her about the next fifty years.",
            "critical_success": "Her reply thanks you for the tip about the biscuit shares and encloses your cut.",
            "success": "She writes 'Thanks, will do' and you feel you've helped.",
            "mild_success": "She says she doesn't believe in mobile telephones.",
            "mild_failure": "Your warning comes back with the spellings corrected.",
            "failure": "She thinks you're rude and stops writing.",
            "critical_failure": "She tells Alan, Alan tells the paper, and the council of 1974 sends you a fine.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
