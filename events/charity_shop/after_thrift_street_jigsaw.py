# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_street_jigsaw [charity_shop/street_jigsaw.py]: put_it_at_the_bottom_of_the_pile on a win (in 2 to 8 days)
# --- End of story links ---

# Follows thrift_street_jigsaw, when "put_it_at_the_bottom_of_the_pile" went well.

EVENT = {
    "id": "after_thrift_street_jigsaw",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "thrift_street_jigsaw",
        "option": "put_it_at_the_bottom_of_the_pile",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Somebody Else's Jigsaw",
    "description": "You left the jigsaw of your own street in the charity shop. Now Mr Pemberton has bought it, and he's at your door, very upset: **'I've done the edges. Why is your light on in the picture?'**",
    "options": [
        {
            "label": "Help him finish it",
            "description": "Face it together.",
            "critical_success": "The last piece shows the two of you sharing a biscuit, so you do. Best evening either of you has had in weeks.",
            "success": "It's a perfectly nice picture in the end. He's much relieved.",
            "mild_success": "You finish all but one piece, and agree to leave it.",
            "mild_failure": "He argues about how you're doing it for three hours.",
            "failure": "The picture shows his hedge badly trimmed, and he blames you.",
            "critical_failure": "The pieces rearrange themselves every time he blinks.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Switch your light off",
            "description": "And see what happens.",
            "critical_success": "He checks the box, roars with laughter and gives you a fiver for the most fun he's had all year.",
            "success": "He says the picture's gone dark too, decides that's proper and goes home.",
            "mild_success": "He goes away, muttering about wiring.",
            "mild_failure": "He sends a note about your electricity.",
            "failure": "Every light in the street goes out, and he knows who started it.",
            "critical_failure": "The picture light stays on. So does yours. You're not touching the switch.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Buy it off him",
            "description": "Put it somewhere safe.",
            "critical_success": "He gets a good price, you get the jigsaw in your loft, and inside the box is an old savings note.",
            "success": "You pay him and put it away. Out of sight at last.",
            "mild_success": "He charges extra for the edges, already done.",
            "mild_failure": "He sells you the box and keeps a few pieces.",
            "failure": "You drop the lot on the way up the stairs.",
            "critical_failure": "It's back in his porch by morning, and he wants paying again.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-S",
            },
        },
    ],
}
