# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_new_pupil [geese/after_geese_new_pupil.py]: copy_its_homework on a loss (in 2 to 8 days)
#   after_geese_new_pupil_well [geese/after_geese_new_pupil_well.py]: copy_its_homework on a win (in 2 to 8 days)
# --- End of story links ---

# School: a goose joins the class.

EVENT = {
    "id": "geese_new_pupil",
    "title": "The New Pupil",
    "description": "There's a new pupil in your class, and it's a goose on an exchange visit. It has a school bag, a ruler and sits up much straighter than anyone else.\n\nThe only free chair is next to yours.",
    "stages": ["teen"],
    "options": [
        {
            "label": "Show it round",
            "description": "Canteen, toilets, the good radiator.",
            "critical_success": "You're such a good guide that the goose writes home about you. A very grand invitation to tea soon arrives.",
            "success": "The goose takes notes on everything and thanks you with a smooth grey pebble, a great compliment.",
            "mild_success": "The tour goes well until the canteen, which the goose complains about.",
            "mild_failure": "You take it past the duck display in the biology corridor. Awkward.",
            "failure": "You lose it for an hour. It turns up running the staff room.",
            "critical_failure": "You show it into the cookery room on the day the class is stuffing a bird. It never forgives you.",
            "checks": {"social": 1},
            "conduct": "kind",
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"social": "+M", "academics": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Copy its homework",
            "description": "Look at that neat beakwriting.",
            "critical_success": "Full marks, and the goose is flattered that anyone wants to. It offers to help you properly from now on.",
            "success": "You get a very good grade and nobody finds out.",
            "mild_success": "You get away with it, though your answers include two honks.",
            "mild_failure": "You copy its name at the top as well.",
            "failure": "Your teacher spots the muddy print you carefully traced.",
            "critical_failure_effects": {"social": -25},
            "critical_failure": "The goose sees, stands on its chair and loudly tells the whole class what you did.",
            "conduct": "shifty",
            "effects": {"academics": "+M"},
            "failure_effects": {"academics": "-M", "stress": 20},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Compete for top of the class",
            "description": "You were top. Were.",
            "critical_success": "You beat it by one mark in a test that goes down in school history. It shakes your hand with its wing.",
            "success": "You're equal all term. You both get much cleverer.",
            "mild_success": "The goose wins, but only just, and admits it.",
            "mild_failure": "The goose wins and is very nice about it, which is worse.",
            "failure": "You revise all night and fall asleep on the paper.",
            "critical_failure": "The goose beats you at everything, including PE, art and being your class teacher's favourite.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"academics": "+L", "intelligence": "+M"},
            "failure_effects": {"stress": 20, "happiness": "-S"},
        },
    ],
}
