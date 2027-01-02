# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_goose_vendetta [pets_and_animals/goose_vendetta.py]: offer_a_peace_loaf on a win (in 5 to 15 days)
# --- End of story links ---

# After the peace loaf, the goose invites you to tea.

EVENT = {
    "id": "pet_goose_peace_dinner",
    "faction": "geese",
    "title": "Dinner With the Enemy",
    "description": "An invitation arrives, written in mud on a paper plate. The goose from the bread roll business, the one you made peace with over a loaf of bread, would like you to dine at the park. Dress code: smart. Bring bread. There will be speeches.",
    "once": True,
    "after": {
        "event": "pet_goose_vendetta",
        "option": "offer_a_peace_loaf",
        "outcome": "win",
        "in_days": [5, 15],
    },
    "conditions": {
        "flags": ["-wanted_geese"],
    },
    "options": [
        {
            "label": "Bring your finest sourdough",
            "description": "Show them you mean it.",
            "critical_success": "The geese rise as one to honk you. You are declared a friend of the pond, which is not offered lightly.",
            "success": "The sourdough goes down very well. Your goose gives a short speech, mostly honks, clearly warm.",
            "mild_success": "The bread is accepted after some inspection.",
            "mild_failure": "A junior goose says it's a bit chewy. There is a silence.",
            "failure": "The crust breaks a beak. Dinner ends early.",
            "critical_failure": "It's still dough in the middle. The peace talks are reopened, loudly.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+M",
                "money": "-XS",
            },
        },
        {
            "label": "Make a speech of your own",
            "description": "About bread, forgiveness and new beginnings.",
            "critical_success": "There isn't a dry eye on the pond. Three ducks ask you to do their wedding.",
            "success": "Your speech is short and sincere. The geese honk their approval.",
            "mild_success": "They clap with their feet. Some of them.",
            "mild_failure": "You mention Christmas. You move on quickly.",
            "failure": "You say 'what's good for the goose' and can't get out of the sentence.",
            "critical_failure": "You use the word 'roast'. You leave by the hedge.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
            },
        },
        {
            "label": "Sit quietly and eat grass",
            "description": "Do what the others do.",
            "critical_success": "Your grass-eating is so dignified that you're offered a seat on the pond committee.",
            "success": "You nibble politely. Your goose looks proud to have brought you.",
            "mild_success": "You manage one blade. It's noted, and appreciated.",
            "mild_failure": "You pick the wrong tuft and are moved down the table.",
            "failure": "Hay fever. You sneeze on the guest of honour.",
            "critical_failure": "The grass was the centrepiece.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
        },
        {
            "label": "Send your apologies",
            "description": "It's a paper plate. Do you really have to go?",
            "critical_success": "The geese understand entirely and deliver you a doggy bag, or goose bag, at the door.",
            "success": "They take it well. A single feather comes through the letterbox, which is polite.",
            "mild_success": "They're a little put out, but the peace holds.",
            "mild_failure": "Somebody honks at your window at five the next morning.",
            "failure": "The geese are insulted and leave something on your step.",
            "critical_failure": "They hold the dinner in your front garden instead.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
