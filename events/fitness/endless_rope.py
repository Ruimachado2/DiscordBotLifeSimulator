# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_rope_boy_comes_down [fitness/fitness_rope_boy_comes_down.py]: ask_the_1987_boy_to_come_down on a win (in 60 to 120 days)
# --- End of story links ---

# The Rope in the PE Hall

EVENT = {
    "id": "fitness_endless_rope",
    "stages": ["teen"],
    "title": "The Rope in the PE Hall",
    "description": (
        "It's rope-climbing day in PE. The rope hangs from the ceiling of "
        "the sports hall and disappears into the dark above the lights. "
        "Nobody has ever seen the top.\n\n"
        "Older pupils say a boy climbed it in 1987 and still sends Christmas cards from up there."
    ),
    "options": [
        {
            "label": "Climb to the very top",
            "description": "Find out what's up there.",
            "critical_success": "You reach the top and find a cosy room with the 1987 boy, not a day older, who gives you a biscuit and a certificate. You slide down a legend.",
            "success": "You climb higher than anyone in school history and touch the ceiling. A gold star and eternal glory.",
            "mild_success": "You get two-thirds of the way up before your arms turn to string. Still a school record.",
            "mild_failure": "You get a few metres up and then slide down with a rope burn the shape of a snake.",
            "failure": "You slip off halfway up and land on the crash mat, then bounce off the crash mat onto the floor.",
            "critical_failure": "You climb so high the rope comes loose from the ceiling and you come down first, followed by all four hundred metres of it.",
            "deadly": "Flattened by four hundred metres of school climbing rope",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+M", "social": "+M", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "sets": {"flags": ["mood_smug"]},
        },
        {
            "label": "Climb a respectable bit",
            "description": "Just enough not to be laughed at.",
            "critical_success": "You climb a modest amount with such good form that the PE teacher uses you as the example for the whole year.",
            "success": "A solid effort. You get a nod from the PE teacher, which from him is basically a medal.",
            "mild_success": "Up a bit, down a bit. Nobody laughs. A win.",
            "mild_failure": "You hang there like a sock on a line for a minute and then drop.",
            "failure": "You can't get off the floor. You end up just hugging the rope.",
            "critical_failure": "Your shorts get caught on the knot. The rest is too painful to describe.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Forge a note from your mum",
            "conduct": "shifty",
            "description": "'Please excuse my child from ropes, owing to a fear of heights and ropes.'",
            "critical_success": "The note is so good the teacher frames it. You spend the lesson on the bench reading a comic.",
            "success": "Excused. You watch from the bench, warm and smug.",
            "mild_success": "The teacher squints at the note but lets you off. You have to hold the rope for everyone else.",
            "mild_failure": "You spelt your own surname wrong. Detention and the rope.",
            "failure": "The teacher phones your mum right there. She's not pleased. Climb the rope.",
            "critical_failure": "Your mum turns up at school, climbs the rope herself to make a point, and is cheered by the whole year. You will never live this down.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask the 1987 boy to come down",
            "description": "Shout up into the dark.",
            "critical_success": "A voice answers. 'Is it home time?' it says. It thanks you for asking and promises to come down when it's finished its card. You're in the local paper.",
            "success": "A Christmas card floats down from the dark addressed to you. It says 'Thanks for asking'. Spooky and lovely.",
            "mild_success": "Something up there coughs. Everyone screams and PE is cancelled. Result.",
            "mild_failure": "Nothing answers. Everyone laughs at you. Then a sock falls down.",
            "failure": "The PE teacher makes you climb up and ask him in person.",
            "critical_failure": "A whole box of 1987 Christmas cards comes down on your head. A lot of them. A lot of years.",
            "effects": {"happiness": "+M", "social": "+S"},
        },
    ],
}
