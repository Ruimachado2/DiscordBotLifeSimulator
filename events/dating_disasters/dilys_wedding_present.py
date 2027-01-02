# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_great_aunt_dilys [dating_disasters/great_aunt_dilys.py]: stay_in_character on mild success or high success (in 8 to 20 days)
# --- End of story links ---

# Great-Aunt Dilys still believes in the engagement.

EVENT = {
    "id": "date_dilys_present",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "From Dilys, With Love",
    "description": "A very large parcel has arrived, labelled 'TO THE HAPPY COUPLE'. You're not in any couple. Great-Aunt Dilys still thinks you're engaged to the stranger from the bus stop, and she has been knitting for you.",
    "after": {
        "event": "date_great_aunt_dilys",
        "option": "stay_in_character",
        "outcome": ["success", "mild_success"],
        "in_days": [8, 20],
    },
    "options": [
        {
            "label": "Keep it",
            "description": "It's technically addressed to you.",
            "critical_success": "Inside is the finest quilt you have ever owned and an envelope of 'something towards the day'. You sleep like royalty.",
            "success": "It's a quilt, with your initial and a stranger's. It's very warm.",
            "mild_success": "It's a tea cosy the size of a tent.",
            "mild_failure": "It's two matching jumpers. You wear both.",
            "failure": "It's a souvenir plate with your face on, from memory.",
            "critical_failure": "It's a cradle. There's a note about 'next'.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Send it back with the truth",
            "conduct": "honest",
            "description": "It's gone on long enough.",
            "critical_success": "Dilys writes back straight away: 'Knew it. Keep the quilt. Christmas is at two.' You've got yourself an aunt.",
            "success": "She sends a card saying she is sad but not surprised, with some fudge.",
            "mild_success": "The parcel comes back with the fudge removed.",
            "mild_failure": "She thinks you've split up and posts a consolation casserole.",
            "failure": "She rings the whole family, who ring you.",
            "critical_failure": "She arrives with the parcel, and a suitcase.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sell it online",
            "conduct": "selfish",
            "description": "'Hand-knitted, one previous fiction.'",
            "critical_success": "A collector of Dilys knitwear, a real and serious hobby, pays more for it than you'd have believed possible.",
            "success": "It sells by teatime to a very tall man.",
            "mild_success": "It sells, minus the postage, which is very expensive.",
            "mild_failure": "Nobody bids. It watches you from the chair.",
            "failure": "Great-Uncle Bernard buys it, and asks awkward questions.",
            "critical_failure": "Dilys is the winning bidder. She leaves one star.",
            "checks": {"intelligence": 1},
            "critical_success_effects": {"money": 200},
            "effects": {"money": "+S"},
            "failure_effects": {"stress": "+XS", "social": "-S"},
        },
    ],
}
