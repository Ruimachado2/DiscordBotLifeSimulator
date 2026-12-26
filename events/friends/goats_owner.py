# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_surprise_cupboard [friends/surprise_cupboard.py]: negotiate_with_the_goat on a win (in 4 to 10 days)
# --- End of story links ---

# Follows the goat from the surprise party cupboard.

EVENT = {
    "id": "friend_goats_owner",
    "once": True,
    "stages": ["teen", "young_adult", "adult"],
    "title": "Somebody's Goat",
    "description": "The goat from the surprise party has settled in nicely. It has eaten a curtain.\n\nNow there's a woman at the door with a lead, a photo and one damp eye. 'That's my Barbara,' she says.",
    "conditions": {"pets": {"min": 1}},
    "after": {
        "event": "friend_surprise_cupboard",
        "option": "negotiate_with_the_goat",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "options": [
        {
            "label": "Give Barbara back",
            "description": "It's the right thing.",
            "critical_success": "Barbara's owner is so grateful that she hands you an envelope of reward money and a lifetime of goat cheese.",
            "success": "You hand Barbara over. There is a small, damp goodbye.",
            "mild_success": "You hand her over, minus one of your shoes, which Barbara keeps.",
            "mild_failure": "Barbara will not go. It takes an hour and a trail of crisps.",
            "failure": "Her owner notes that Barbara has gained weight and sends you the diet bill.",
            "critical_failure": "Barbara leaves through your patio door on her way out, to make a point.",
            "effects": {"stress": "-M", "social": "+S"},
            "sets": {"pets": "-1"},
            "failure_sets": {"pets": "-1"},
        },
        {
            "label": "Let Barbara choose",
            "description": "Stand at either end of the hall.",
            "critical_success": "Barbara trots to you without a glance back. Her owner admits defeat and throws in the lead for free.",
            "success": "Barbara thinks about it and picks you. Her owner asks for visiting rights.",
            "mild_success": "Barbara picks your sofa, which you're attached to, so she stays.",
            "mild_failure": "Barbara goes to her owner, then comes back for your other curtain, then goes.",
            "failure": "Barbara walks straight past you without any sign of recognition and gets in the woman's car.",
            "critical_failure": "Barbara picks neither of you and leaves with the postman.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_sets": {"pets": "-1"},
        },
        {
            "label": "Claim she's a different goat",
            "description": "Barbara who?",
            "critical_success": "You dress Barbara in a little hat and call her Keith. The woman apologises to Keith and leaves. Flawless.",
            "success": "The woman squints, shrugs and goes to try next door. The goat is yours.",
            "mild_success": "She isn't sure. She says she'll be back with a better photo, but she never is.",
            "mild_failure": "Barbara answers to 'Barbara', immediately and loudly.",
            "failure": "The woman produces a matching curtain-eating history. Barbara goes home.",
            "critical_failure": "The woman tells the whole town you're a goat thief, with posters, and takes Barbara too.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "failure_sets": {"pets": "-1"},
        },
    ],
}
