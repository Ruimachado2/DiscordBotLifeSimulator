# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_last_loaf [geese/after_geese_last_loaf.py]: offer_to_halve_it on a loss (in 2 to 8 days)
# --- End of story links ---

# Shops: a goose wants the last loaf too.

EVENT = {
    "id": "geese_last_loaf",
    "title": "The Last Loaf",
    "description": "There is one loaf left on the shelf. Your hand is on one end of it. A goose's beak is on the other.\n\nThe shop goes quiet. The assistant suddenly has something to do in the back.",
    "options": [
        {
            "label": "Let the goose have it",
            "description": "It was here a second after you. Say it was first.",
            "critical_success": "The goose is so moved that it honks at the back door, and the baker comes out with a fresh, warm loaf just for you.",
            "success": "The goose takes the loaf, pauses and gives you a small, formal bow. You feel oddly honoured.",
            "mild_success": "The goose takes it without a word, but doesn't hiss. That's a good sign.",
            "mild_failure": "The goose takes the loaf and then your basket, to carry it in.",
            "failure": "The goose takes the loaf and looks at you as if you should have offered butter.",
            "critical_failure": "The goose decides you're pitying it. It is deeply offended and tells the others.",
            "conduct": "kind",
            "sets": {"rep": {"geese": "+2"}},
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Offer to halve it",
            "description": "A peace deal, with crusts.",
            "critical_success": "You split it so exactly that the goose has it framed as an example of fair dealing. The shop gives you both a bun.",
            "success": "Two equal halves. The goose checks, nods and pays for its share in exact change.",
            "mild_success": "The goose accepts, but takes the half with the better crust.",
            "mild_failure": "Your half is visibly bigger. There is a very long silence.",
            "failure": "The goose rejects the deal and leaves with both halves and your dignity.",
            "critical_failure": "The loaf explodes into crumbs as you both pull. You are asked to pay for it and to leave.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Pull!",
            "key": "tug",
            "description": "You were here first and you're keeping it.",
            "critical_success": "You win the loaf with one mighty pull. The goose, to your surprise, salutes a worthy opponent.",
            "success": "You pull it free and reach the till before the goose can try again.",
            "mild_success": "You get most of the loaf. The goose gets the middle.",
            "mild_failure": "The goose lets go suddenly and you sit down in the biscuits.",
            "failure": "The goose wins, and makes sure the whole queue watches it pay.",
            "critical_failure": "You lose the loaf and a button, and the goose writes your name down in a very small book.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "conduct": "selfish",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -15, "stress": 20},
        },
    ],
}
