# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_cursed_conker [sports_and_competitions/cursed_conker.py]: bury_it_in_the_churchyard on a loss (in 3 to 8 days); play_with_the_cursed_conker (in 6 to 15 days)
# --- End of story links ---

# The Conker Comes Home
# Follows playing with (or burying) the conker that cannot lose.

EVENT = {
    "id": "sport_conker_comes_home",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "sport_cursed_conker",
            "option": "play_with_the_cursed_conker",
            "outcome": "any",
            "in_days": [6, 15],
        },
        {
            "event": "sport_cursed_conker",
            "option": "bury_it_in_the_churchyard",
            "outcome": "loss",
            "in_days": [3, 8],
        },
    ],
    "title": "Something Small on the Doorstep",
    "description": "There's a conker on the doorstep. Black, glossy, humming. It has threaded its own string.\n\nIt wants a match. It has been practising on the gnomes next door, and the gnomes have lost.",
    "options": [
        {
            "label": "One more match",
            "description": "Then we're done. Promise.",
            "critical_success": "You lose on purpose, beautifully. The conker is so surprised it retires, and leaves you its luck.",
            "success": "A tense game against your own best conker. It wins, takes a bow and rolls away satisfied.",
            "mild_success": "It wins, and wins, and finally gets bored around midnight.",
            "mild_failure": "It wants best of ninety-nine.",
            "failure": "It cracks your knuckles for sport and stays for tea.",
            "critical_failure": "It beats you so thoroughly that your pockets, shoes and bed are full of shells for a month.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15, "stress": "+XS"},
        },
        {
            "label": "Give it to a child",
            "description": "Conkers are for the young.",
            "critical_success": "The child tells it off for showing off. It has never been so happy.",
            "success": "The child paints a face on it and it stops humming at once.",
            "mild_success": "The child takes it, and asks what else you've got.",
            "mild_failure": "The child hands it back, saying it is 'too much'.",
            "failure": "The child's parents return it with a stern note.",
            "critical_failure": "The child and the conker form a team, and they come for your lunch money.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
        },
        {
            "label": "Put it in the oven",
            "description": "It deserves worse than vinegar.",
            "critical_success": "It bakes into an ordinary, friendly conker and hums only at Christmas.",
            "success": "A small pop and then silence.",
            "mild_success": "The kitchen smells of autumn for weeks.",
            "mild_failure": "It hums louder as it warms, and the neighbours knock.",
            "failure": "It explodes like a cork from a bottle and takes the oven door with it.",
            "critical_failure": "It comes out bigger. Much bigger. It breaks your oven on the way out, so you must buy a new one. Then it wants to talk to you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 15},
            "money_lost": {"critical_failure": -140},
        },
    ],
}
