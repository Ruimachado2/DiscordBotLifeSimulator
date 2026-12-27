# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_frogs_in_wellies [camping/frogs_in_wellies.py]: negotiate_terms on a win (in 6 to 15 days)
# May book:
#   camp_slug_deputation [camping/slug_deputation.py]: ask_for_something_in_return on a win (in 5 to 15 days)
# --- End of story links ---

# The Boot Treaty Comes Up for Renewal

EVENT = {
    "id": "camp_boot_treaty",
    "after": {
        "event": "camp_frogs_in_wellies",
        "option": "negotiate_terms",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "title": "The Boot Treaty Comes Up for Renewal",
    "description": "Two frogs have found your house. One carries a very small briefcase. The agreement you reached over your wellies has, it says, a renewal date, and today is it.",
    "options": [
        {
            "label": "Renew on the same terms",
            "description": "A saucer of rainwater has never hurt anyone.",
            "critical_success": "They're so pleased that they add a clause making every puddle in your path ankle deep at most.",
            "success": "Signed with a wet foot. The frogs bow and leave.",
            "mild_success": "They renew, for one boot only.",
            "mild_failure": "The saucer is the wrong saucer. They send it back for review.",
            "failure": "You use tap water. There is an outcry.",
            "critical_failure": "You tread on the briefcase. It was the only copy.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
        },
        {
            "label": "Ask for something in return",
            "description": "It's a treaty. It goes both ways.",
            "critical_success": "They agree to eat every slug near your door for life and apologise for not offering sooner.",
            "success": "They agree to see to the slugs. You shake on it, damply.",
            "mild_success": "You get the slugs on alternate Tuesdays.",
            "mild_failure": "They take your request away to a committee of frogs.",
            "failure": "They call you greedy and put it in writing, very small.",
            "critical_failure": "They walk out, and send the slugs round instead.",
            "difficulty": "hard",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
        },
        {
            "label": "Say the wellies are at the back of the cupboard",
            "description": "Let it quietly lapse.",
            "critical_success": "The frogs agree that nobody can honour a treaty they can't find, and give you a humbug.",
            "success": "They nod gravely, stamp something and go.",
            "mild_success": "They leave one frog to check the cupboard.",
            "mild_failure": "They want to see the cupboard. All of it.",
            "failure": "They find the wellies by the front door, where they are.",
            "critical_failure": "A frog moves into the cupboard to keep an eye on things.",
            "difficulty": "easy",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
