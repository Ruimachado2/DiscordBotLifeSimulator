# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   college_name_tape_owner [college/laundrette_name_tape.py]: buy_a_new_one_at_the_charity_shop on high failure (in 4 to 14 days)
# --- End of story links ---

# The Laundrette Shrinkage

EVENT = {
    "id": "college_laundrette_shrinkage",
    "stages": ["young_adult"],
    "conditions": {"flags": ["student"]},
    "title": "The Laundrette Shrinkage",
    "description": (
        "You put your one good jumper on a boil wash because the dial was "
        "stuck. It now fits a hamster, and not a large one.\n\n"
        "The laundrette attendant holds it up, looks at you and says: "
        "'Happens every term.'"
    ),
    "options": [
        {
            "label": "Wear it anyway",
            "description": "Fashion is a bold choice.",
            "critical_success": "A passing student says it is the best crop top they have ever seen. Three people ask where you bought it.",
            "success": "You wear it like a statement. People assume it was on purpose.",
            "mild_success": "It is a bit tight, but you survive the day with your dignity half intact.",
            "mild_failure": "You can only raise your arms to shoulder height. Doors are a challenge.",
            "failure": "A seam splits in the library. The silence is very polite and very long.",
            "critical_failure": "It splits in the middle of a seminar and you leave the room with a lever-arch file held across your chest.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} shrinks one too, in solidarity. You are now a look.",
                    "mild_success": "{friend} says it's fine, in a high voice.",
                    "failure": "A seam splits in the library and {friend} has to leave the room.",
                }
            ],
        },
        {
            "label": "Try to stretch it back",
            "description": "With patience and a coat hanger.",
            "critical_success": "It stretches to just the right size. It is softer than before and a better colour.",
            "success": "After an hour of tugging it fits again, more or less.",
            "mild_success": "It's wearable, if a bit oddly shaped around the elbows.",
            "mild_failure": "One sleeve is now longer than the other. You look like a very tidy gorilla.",
            "failure": "You pull too hard and the neck stretches into a dress.",
            "critical_failure": "It tears with a loud noise. The attendant looks away tactfully.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Give it to a younger cousin",
            "description": "A hand-me-down in advance.",
            "critical_success": "The cousin adores it, wears it to school daily and sends you a drawing. Your aunt sends biscuits.",
            "success": "It fits the cousin perfectly and they are delighted. You feel generous.",
            "mild_success": "The cousin accepts it politely. It may be worn at Christmas.",
            "mild_failure": "The cousin points out that it smells of laundrette. They are right.",
            "failure": "The cousin's parent suspects you of teasing. Family politics follow.",
            "critical_failure": "The cousin cries because it is not a dinosaur jumper. Your aunt stops talking to you for a week.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
        {
            "label": "Buy a new one at the charity shop",
            "description": "A fresh start for a few pounds.",
            "critical_success": "You find a gorgeous wool jumper for two pounds. It has a tiny label from a very smart shop.",
            "success": "You find a decent jumper that fits. It smells faintly of someone's attic, in a nice way.",
            "mild_success": "It's a bit itchy, but it's warm, and it was cheap.",
            "mild_failure": "The only jumper is bright orange and says 'Ask Me About Jam'.",
            "failure": "You choose a jumper and discover there is a name tape inside. It reads 'Do Not Resell'.",
            "critical_failure": "The jumper you bought turns out to be a lecturer's donation. They spot you wearing it on Monday.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
        },
    ],
}
