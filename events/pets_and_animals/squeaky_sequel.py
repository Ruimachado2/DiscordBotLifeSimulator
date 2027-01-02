# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_vet_bill [pets_and_animals/vet_bill.py]: make_it_famous on a big win (in 6 to 16 days)
# --- End of story links ---

# The viral rubber duck video wants a follow-up.

EVENT = {
    "id": "pet_squeaky_sequel",
    "conditions": {"pets": {"min": 1}},
    "once": True,
    "followup_only": True,
    "after": {
        "event": "pet_vet_bill",
        "option": "make_it_famous",
        "outcome": "big_win",
        "in_days": [6, 16],
    },
    "title": "Squeaky: The Sequel",
    "description": "The pet food people are back. A million viewers want to know what Squeaky does next, and a man with a camera is in your kitchen.\n\n{pet} has not swallowed anything since. The man has brought a small rubber duck, just in case.",
    "options": [
        {
            "label": "Send the duck away",
            "description": "{pet} is retired from ducks.",
            "critical_success": "The advert becomes a gentle one about a healthy dinner. {pet} is very good at it, and the pay is excellent.",
            "success": "They film {pet} eating proper food like a proper animal. Everyone is paid.",
            "mild_success": "They use a still photo and pay you a little for it.",
            "mild_failure": "The man sulks and films your washing up instead.",
            "failure": "He leaves the duck behind 'by accident'. You spend the day guarding it.",
            "critical_failure": "The fans decide you won't let Squeaky speak. They are all angry about it online.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Let {pet} improvise",
            "description": "No script, no duck, just talent.",
            "critical_success": "{pet} looks straight into the camera and sneezes. Everyone watches it this month.",
            "success": "{pet} chases its tail all through the filming. Perfect. All done.",
            "mild_success": "{pet} falls asleep. They add music and call it art.",
            "mild_failure": "{pet} eats the lens cap. You are back at the vet, but only briefly.",
            "failure": "{pet} goes for the man's sandwich on camera and the company cancels the advert.",
            "critical_failure": "{pet} eats the microphone. The sequel is just muffled chewing and a bill.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"money": "-M", "stress": "+XS"},
            "money_lost": {"mild_failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Say the fame is over",
            "description": "Back to being a normal household.",
            "critical_success": "You all go for a long walk and nobody films anything. Bliss.",
            "success": "The camera man goes. {pet} seems relieved.",
            "mild_success": "A few fans still wave at the window. It's manageable.",
            "mild_failure": "Someone films you saying no. It does quite well.",
            "failure": "The man stays for lunch and most of tea.",
            "critical_failure": "The headline is 'SQUEAKY'S OWNER: WHAT ARE THEY HIDING?'.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
