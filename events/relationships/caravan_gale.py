# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_caravan_gale [relationships/after_rel_caravan_gale.py]: cuddle_up_and_play_board_games on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Caravan in the Gale

EVENT = {
    "id": "rel_caravan_gale",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Caravan in the Gale",
    "description": (
        "You and {partner} have taken a romantic caravan holiday on a "
        "cliff-top, out of season. The brochure said 'breezy'.\n\n"
        "It is not breezy. It's a gale. The caravan is rocking like a boat. "
        "A sheep has just flown past the window, looking calm about it."
    ),
    "options": [
        {
            "label": "Hold onto the awning",
            "description": "Somebody has to stop it blowing away.",
            "critical_success": "You hold the awning through the storm like a hero. At dawn, {partner} brings you tea and calls you the bravest person alive.",
            "success": "You save the awning. {partner} is deeply impressed and makes you a hot chocolate.",
            "mild_success": "You save half the awning. The other half is in Wales. {partner} thinks it's the thought that counts.",
            "mild_failure": "The awning lifts you three feet off the ground and drops you in a puddle. You let go after that.",
            "failure": "The awning carries you into a gorse bush. You spend the rest of the holiday picking out thorns.",
            "critical_failure": "The awning lifts you off the cliff like a kite, and you are never seen in this county again.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_runaway_caravan"}]},
                    "success": "You have seen a caravan set off down a hill before, and you are not doing that again. You save the awning. {partner} is deeply impressed.",
                    "mild_failure": "You cling on, muttering 'not again', while the awning drags you across two pitches.",
                    "critical_failure": "The caravan sets off down the slope with you attached. Somewhere, Uncle Ron would be proud.",
                }
            ],
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": -25},
            "deadly": "Pulled off a cliff like a kite by the cover of a caravan",
        },
        {
            "label": "Cuddle up and play board games",
            "description": "Let it rock. You've got Scrabble.",
            "critical_success": "The storm is cosy from inside. You play games all night, laugh till you ache, and agree it's your favourite holiday ever.",
            "success": "A wonderful night of board games and biscuits. The caravan rocks you both to sleep.",
            "mild_success": "Nice, though the Scrabble tiles keep sliding to one end of the caravan. You end up spelling 'HELP'.",
            "mild_failure": "{partner} plays a word you're sure isn't real. The gale is nothing compared to the argument.",
            "failure": "The caravan tips and every piece of every game ends up in your hair. You don't speak until morning.",
            "critical_failure": "The caravan rolls three fields over in the night. You wake up on a farm, still mid-game. The farmer wants to play.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_board_game"}]},
                    "success": "{partner} suggests Uncle Desmond's game. 400 rules later the gale has blown itself out and neither of you noticed.",
                    "mild_success": "You teach {partner} the rules of Desmond's game. You're still on the rules at dawn.",
                    "failure": "Desmond's biting spinner gets loose as the caravan tips. You don't speak until it's found.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Drive to a hotel",
            "conditions": {"experiences": ["driving"]},
            "description": "Pack the car. Find a roof that doesn't move.",
            "critical_success": "The only hotel left puts you in the honeymoon suite. You're upgraded, warm and smug.",
            "success": "You find a lovely little hotel with a log fire. The holiday is saved.",
            "mild_success": "The hotel is grim, but it doesn't move. That's all you ask.",
            "mild_failure": "Every hotel is full. You sleep in the car park of a garden centre.",
            "failure": "You get lost in the storm and end up back at the caravan, which has rotated to face the other way.",
            "critical_failure": "The hotel is haunted. The ghost complains about the noise from the gale all night.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Make it an adventure",
            "description": "Raincoats on. Go and look at the sea.",
            "critical_success": "You watch the waves together on the cliff path and see a rainbow at sunset. {partner} kisses you in the spray. Pure romance.",
            "success": "You get soaked, laugh a lot and come back glowing. It's a story you'll tell for years.",
            "mild_success": "You get very wet and see one wave. It's a good wave, though.",
            "mild_failure": "{partner}'s umbrella turns inside out and flies away. It was their nan's. They go quiet.",
            "failure": "A wave soaks you both to the bone. You're both ill for the rest of the week.",
            "critical_failure": "The wind takes your trousers, and {partner} is very embarrassed. You return to the caravan together, in silence, in your underwear.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -20},
            "critical_success_sets": {"flags": ["mood_in_love"]},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Sleep in Ron's caravan instead",
            "description": "It's survived a hill. And France, maybe.",
            "conditions": {"flags": ["item_uncle_rons_caravan"]},
            "critical_success": "Uncle Ron's old caravan is parked behind the hedge, and it doesn't move at all. You sleep like two little mice and wake to a sunrise even better than the brochure promised.",
            "success": "Ron's caravan doesn't so much as wobble. There's even a tin of soup in the cupboard.",
            "mild_success": "It's steady, though it smells strongly of Uncle Ron.",
            "mild_failure": "Ron's handbrake isn't what it was. You spend the night holding it.",
            "failure": "The door sticks and you're both in the gale in your pyjamas until dawn.",
            "critical_failure": "Ron's caravan sets off on another of its trips, with both of you in it. You wake up in a car park forty miles away.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
    ],
}
