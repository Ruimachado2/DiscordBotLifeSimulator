# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_draughts [geese/after_geese_draughts.py]: play_your_best on a win (in 2 to 8 days)
# --- End of story links ---

# The park: an elderly goose wants a game.

EVENT = {
    "id": "geese_draughts",
    "title": "A Game of Draughts",
    "description": "A very old goose sits alone at the stone table in the park with a draughts board set out. It taps the empty seat with one foot.\n\nA small crowd of geese gathers, as if this matters a great deal.",
    "options": [
        {
            "label": "Play your best",
            "description": "It would be rude not to try.",
            "critical_success": "A game for the ages. You win by one piece, and the old goose presents you with that piece to keep in your memory, then takes it back.",
            "success": "You win fairly. The goose bows, and so does the crowd.",
            "mild_success": "A draw after two hours. Everyone seems satisfied.",
            "mild_failure": "You lose in a way you still don't understand.",
            "failure": "You lose in four moves. The crowd winces.",
            "critical_failure": "You knock the board over while losing. It looks exactly like you meant to.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Let it win",
            "description": "It looks as if it needs one.",
            "critical_success": "You lose so artfully that it's the happiest goose alive. It teaches you an opening nobody else knows.",
            "success": "It wins, beams and pats your hand with a wing.",
            "mild_success": "It wins, though it gave you an odd look at move six.",
            "mild_failure": "It notices and makes you start again, properly.",
            "failure": "It notices, sweeps the board clear and turns its back on you.",
            "critical_failure": "Losing on purpose is the gravest insult in goose draughts. The crowd is appalled.",
            "conduct": "kind",
            "checks": {"social": 1},
            "sets": {"rep": {"geese": "+2"}},
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Move a piece while it blinks",
            "description": "Geese do blink. Rarely.",
            "critical_success": "Flawless. You win, and the goose puts it down to old age.",
            "success": "You get away with it and take the game.",
            "mild_success": "You move it, lose your nerve and move it back.",
            "mild_failure": "The goose slowly moves your piece back without looking at you.",
            "failure": "A dozen witnesses honk at once.",
            "critical_failure_effects": {"health": -18, "stress": 20},
            "critical_failure": "You're chased round the bandstand by the old goose, who turns out to be very fast.",
            "conduct": "shifty",
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "failure_sets": {"rep": {"geese": "-2"}},
        },
    ],
}
