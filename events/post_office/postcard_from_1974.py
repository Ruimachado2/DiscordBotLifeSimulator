# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_pearl_replies [post_office/pearl_replies.py]: write_back on a win (in 3 to 9 days)
# --- End of story links ---

# Wish You Were Here, 1974

EVENT = {
    "id": "post_postcard_from_1974",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Wish You Were Here, 1974",
    "description": "A postcard drops onto your mat, postmarked 1974. 'Weather grim, donkey bit Alan, do write. Love, Pearl.' There's an address on a seafront.",
    "options": [
        {
            "label": "Write back to Pearl",
            "description": "It's only polite, even this late.",
            "critical_success": "You write such a lovely letter that it practically posts itself, humming, into the box.",
            "success": "You send your news and ask after Alan's bite.",
            "mild_success": "You write two lines and draw a donkey. It'll do.",
            "mild_failure": "You use the wrong stamp and have to pay the difference.",
            "failure": "Your letter comes back marked 'Not yet'.",
            "critical_failure": "The postbox takes the letter, your pen and your house keys. You pay for new ones.",
            "key": "write_back",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Track down Alan",
            "description": "Someone should know about this donkey.",
            "critical_success": "You find Alan, now very old, who shows you the scar and insists on treating you to a slap-up lunch and a wad of notes.",
            "success": "Alan's nephew is thrilled and tells you the whole saga over tea.",
            "mild_success": "You find an Alan. Wrong Alan, but he's had a donkey.",
            "mild_failure": "A whole afternoon in the records and nothing but a parking dispute.",
            "failure": "The Alan you find wants to know who's been reading his post.",
            "critical_failure": "You accuse a stranger of being bitten by a donkey, loudly, in a garden centre.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
        },
        {
            "label": "Stick it on the fridge",
            "description": "A nice picture of a pier.",
            "critical_success": "Visitors love it, and one is a collector who pays handsomely to photograph it.",
            "success": "It brightens the kitchen. You feel oddly on holiday.",
            "mild_success": "It keeps falling off.",
            "mild_failure": "You keep reading it and wondering about Alan at night.",
            "failure": "The fridge magnet snaps and takes a mug with it.",
            "critical_failure": "The card smells stronger of seaweed every day until you have to throw out the lot in the fridge.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Ask Norman if he knew her",
            "description": "He was alive in 1974.",
            "critical_success": "Norman did Pearl's accounts. He finds an unclaimed something in your name, don't ask how, and it's plenty.",
            "success": "The glass slides to 'LOVELY WOMAN. SEND MY REGARDS.' You add them to your reply.",
            "mild_success": "Norman says he'd have to check his files.",
            "mild_failure": "Norman wants to talk about the donkey's tax status.",
            "failure": "Norman says his clients' business is private, for ever.",
            "critical_failure": "Norman is very cross that you've only just asked, and audits your sock drawer.",
            "conditions": {
                "happened": [
                    {
                        "event": "friend_haunted_sleepover",
                        "option": "let_norman_talk",
                        "outcome": "win",
                    },
                ],
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
