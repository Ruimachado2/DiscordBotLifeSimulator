# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_mascot_blind_date [dating_disasters/mascot_blind_date.py]: demand_to_see_their_face on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_mascot_blind_date, when "demand_to_see_their_face" went well.

EVENT = {
    "id": "after_date_mascot_blind_date",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_mascot_blind_date",
        "option": "demand_to_see_their_face",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": "single"},
    "title": "The Badger Needs a Stand-in",
    "description": "You were the one who asked to **see under the badger head**, and there was a perfectly nice person in there. They have texted: they've lost their voice, the football club has a match on Saturday, and you're the only person they trust with the suit.",
    "options": [
        {
            "label": "Wear the badger",
            "description": "Two metres of foam, one afternoon.",
            "critical_success": "You dance so well that the club sings your name all the way home, and the chairman presses an envelope into your paw.",
            "success": "You wave, you wiggle, you high-five forty children. It's a marvellous, sweaty afternoon.",
            "mild_success": "You manage the first half before you overheat, but the children are none the wiser.",
            "mild_failure": "You can't see out of the mouth and spend the match waving at a fence.",
            "failure": "You trip over your own feet at kick-off and lie there like a dropped rug.",
            "critical_failure": "The head gets stuck with you inside it, and you go home on the bus as a badger.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Coach someone else into it",
            "description": "Recruit a volunteer from the queue at the chip shop.",
            "critical_success": "Your volunteer is a natural, and the club now owes you two season tickets and a pie.",
            "success": "You find a keen pensioner who takes to the suit like a duck to water.",
            "mild_success": "Your volunteer does fine, though they insist on keeping their hat on over the head.",
            "mild_failure": "Your volunteer takes one sniff of the costume and remembers another appointment.",
            "failure": "Your volunteer heads off in the suit and isn't seen again until teatime, at a wedding.",
            "critical_failure": "Your volunteer picks a fight with the other team's mascot, and you're named as their manager.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
            "checks": {"social": 1},
        },
        {
            "label": "Send soup instead",
            "description": "It's what they ordered last time.",
            "critical_success": "The soup cures their voice overnight. They send you a tiny knitted badger in thanks.",
            "success": "They're touched, and croak a very warm thank you.",
            "mild_success": "The soup arrives lukewarm, but it's the thought that counts.",
            "mild_failure": "You forget that they can't answer the door quickly, and the soup goes cold on the step.",
            "failure": "You send it through the club by mistake, and the whole defence eats it.",
            "critical_failure": "You drop the soup into the badger's feet, which now need washing.",
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
