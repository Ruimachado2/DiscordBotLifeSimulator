# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   altar_offering [altar/altar_offering.py]: offer_pet (in 7 to 20 days)
# --- End of story links ---

# News from the goddess's garden about an offered pet.

EVENT = {
    "id": "altar_pet_postcard",
    "title": "A Postcard From the Garden",
    "description": "A postcard drops through the letterbox with a stone stamp on it. The picture is of a very nice garden. You recognise a familiar shape in the middle of it: the pet you handed to Grizelda, lying in a sunbeam, getting fat. On the back: 'Doing well. Thought you'd want to know. Don't make a thing of it. G.'",
    "faction": None,
    "once": True,
    "conditions": {
        "flags": ["offered_a_pet"],
    },
    "after": {
        "event": "altar_offering",
        "option": "offer_pet",
        "outcome": ["win", "loss"],
        "in_days": [7, 20],
    },
    "options": [
        {
            "label": "Write back",
            "description": "Ask after their tummy.",
            "critical_success": "She replies by return with a tuft of fur and, between the lines, something like friendship. You sleep properly for the first time since.",
            "success": "A short reply: 'Tummy fine. You may visit in dreams.' You do, that night.",
            "mild_success": "She answers with one word: 'Fine.' It's enough.",
            "mild_failure": "Your letter comes back marked 'too soppy'.",
            "failure": "She corrects your spelling and says nothing about the tummy.",
            "critical_failure": "You cry on the letter and the ink runs into something rude about goddesses.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "sets": {
                "rep": {
                    "goddess": "+1",
                },
            },
        },
        {
            "label": "Send a parcel of treats",
            "description": "The good ones.",
            "critical_success": "A thank-you arrives: a single golden apple that tastes of every good afternoon you had together.",
            "success": "The parcel is accepted. You feel you've done right by them.",
            "mild_success": "Grizelda eats half the treats. The rest arrive.",
            "mild_failure": "Sent to the wrong altar. A very minor god of drains is thrilled.",
            "failure": "She returns it: 'They're on a diet.'",
            "critical_failure": "The parcel bursts in the post. Every dog in town knows where you live.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
                "money": "-XS",
            },
            "sets": {
                "rep": {
                    "goddess": "+1",
                },
            },
        },
        {
            "label": "Demand them back",
            "description": "You've had second thoughts.",
            "critical_success": "She sighs for a full minute and lets them visit for one perfect evening. It's more than anyone has ever got out of her.",
            "success": "'No returns,' she writes, but encloses a paw print. You frame it.",
            "mild_success": "'No.' Then, smaller: 'They do miss you a bit.'",
            "mild_failure": "She doesn't reply. Your tea is cold for a week.",
            "failure": "Your shoelaces answer for her.",
            "critical_failure": "A second postcard shows them asleep on a velvet cushion, pointedly facing the other way.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "difficulty": "hard",
            "sets": {
                "rep": {
                    "goddess": "-1",
                },
            },
            "failure_sets": {
                "rep": {
                    "goddess": "-2",
                },
            },
        },
        {
            "label": "Put it on the fridge",
            "description": "Where the good things go.",
            "critical_success": "You smile every time you get the milk. The guilt quietly turns into something gentler.",
            "success": "It goes up with a magnet. That feels right.",
            "mild_success": "You keep looking at it. Mostly fondly.",
            "mild_failure": "It keeps falling off. You keep putting it back.",
            "failure": "The fridge says it finds the whole thing upsetting.",
            "critical_failure": "The picture changes to show them looking straight at you.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
        },
    ],
}
