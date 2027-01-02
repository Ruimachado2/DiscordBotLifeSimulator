# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_unfinished_business [haunted_manor/unfinished_business.py]: any option except pack_your_bags_six_nights_is_plenty (next day); pack_your_bags_six_nights_is_plenty on a loss (next day)
# May book:
#   manor_fork_lesson [haunted_manor/spindle_fork_test.py]: offer_spindle_a_job_for_the_afterlife on a win (in 3 to 10 days)
# --- End of story links ---

# The Inherited Manor, the end (after manor_unfinished_business): the seventh
# night. Laying Spindle to rest or keeping him on wins the house (the
# manor_settled flag); selling to a hotel or losing to the house end it too.

EVENT = {
    "id": "manor_last_night",
    "title": "The Seventh Night",
    "description": (
        "The last night. There is a storm, obviously. At midnight every candle in "
        "Mallowmere Hall lights itself, the portraits turn to face you, and Spindle "
        "appears in his very best tailcoat.\n\n"
        "'The house is listening,' he says. 'Choose well. It has opinions.'"
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Clear his name and let him rest",
            "conduct": "kind",
            "description": "Read the truth aloud to the whole house.",
            "critical_success": "Every portrait applauds. Spindle serves one last perfect dinner, bows, and fades away smiling. The house sighs and settles. It's yours.",
            "success": "You read out the truth. Spindle straightens his tie, says 'thank you', and drifts peacefully into the light. Mallowmere Hall is yours.",
            "mild_success": "Spindle takes a while to go, and keeps coming back to say goodbye again, but he gets there. The house is yours.",
            "mild_failure": "Spindle can't quite let go. The house decides you're not finished yet and turns you out at dawn. No manor.",
            "failure": "Spindle fades halfway and gets stuck as a pair of white gloves. The house blames you and locks you out for good.",
            "critical_failure_effects": {"health": -30},
            "critical_failure": "You read the truth to the wrong portrait. The real Lady Agatha gets very angry, and the house throws you out of an upstairs window.",
            "difficulty": "easy",
            "checks": {"social": 1},
            "conditions": {"flags": ["manor_name_cleared"]},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["manor_settled"], "living": "own_place"},
            "failure_sets": {"flags": ["-manor_heir"]},
        },
        {
            "label": "Put the ruby gravy boat back on the sideboard",
            "description": "Back where it belongs, after two hundred years.",
            "critical_success": "The gravy boat clicks into place and fills with gravy of its own accord. Spindle weeps, bows, and goes to his rest. The manor is yours.",
            "success": "Spindle polishes the gravy boat one last time, sets it down, and fades away content. The house is yours, gravy and all.",
            "mild_success": "The gravy boat wobbles, then stays still. Spindle calms down too, in the end. The house is yours.",
            "mild_failure": "You put it on the wrong sideboard. Spindle can't rest, and the house makes you leave at dawn.",
            "failure": "You drop the gravy boat on the flagstones. The house will not forgive this. You're out by morning.",
            "critical_failure": "The gravy boat shatters into a thousand rubies. Spindle faints, which is hard for a ghost, and the house throws you out.",
            "difficulty": "easy",
            "checks": {"happiness": 1},
            "conditions": {"flags": ["manor_gravy_boat"]},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_settled"], "living": "own_place"},
            "failure_sets": {"flags": ["-manor_heir"]},
        },
        {
            "label": "Offer Spindle a job for the afterlife",
            "description": "Full board, every Sunday off, unlimited polishing.",
            "critical_success": "Spindle accepts with tears in his eyes and makes you a cup of tea so perfect you cry too. You both live there happily ever after. Well, one of you does.",
            "success": "Spindle accepts, on condition you learn the forks. Mallowmere Hall is yours, butler included.",
            "mild_success": "Spindle argues for two Sundays off and a new tray, then accepts. The house is yours.",
            "mild_failure": "Spindle says he couldn't possibly work for someone who owns a microwave. The house agrees and turns you out.",
            "failure": "Spindle quits his job, two hundred years late. The house takes his side, and you're out by morning.",
            "critical_failure": "Spindle is so offended by your wage offer that he haunts the solicitors into giving the house to a cat.",
            "checks": {"social": 1},
            "conditions": {"flags": ["-manor_ghost_cross"]},
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["manor_settled"], "living": "own_place"},
            "failure_sets": {"flags": ["-manor_heir"]},
        },
        {
            "label": "Sell it to Snoozewell Hotels",
            "conduct": "selfish",
            "description": "Their advert says 'a charming haunted holiday'.",
            "critical_success": "Snoozewell pay a fortune and make Spindle head night porter. Guests love him. You get free weekends forever.",
            "success": "Snoozewell buy it for a very nice sum. Spindle grumbles, but the uniforms are smart.",
            "mild_success": "Snoozewell knock the price down because of the 'spectral staff', but it's still a good deal.",
            "mild_failure": "Spindle haunts the hotel's surveyors out of the county. The sale falls through and you pay their taxi.",
            "failure": "Spindle tips soup over the hotel's chief executive. The deal is off and you pay for the dry cleaning.",
            "critical_failure": "Snoozewell's lawyers find a rule saying you owe them money for the trouble. Spindle looks very pleased with himself.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+XL"},
            "sets": {"flags": ["-manor_heir"]},
        },
        {
            "label": "Stay up all night in the east wing",
            "key": "sit_up_all_night_in_the_east_wing",
            "description": "See who gives up first, you or the house. Nobody has lasted till dawn.",
            "critical_success": "At dawn the house creaks, sighs, and opens every curtain for you. Spindle bows low. 'The house accepts you.' It's yours.",
            "success": "The floorboards scream, the wallpaper weeps, and you sit there knitting. At dawn the house gives in. It's yours.",
            "mild_success": "You last until dawn by singing hymns very loudly. The house gives in, mostly to make you stop. It's yours.",
            "mild_failure": "You make it to four in the morning, then the wardrobe opens and you run. The house wins.",
            "failure": "You wake up on the front lawn in your pyjamas, suitcase packed beside you, gates locked. The house wins.",
            "critical_failure": "The east wing folds in on itself like a book. Spindle sighs. 'Nobody ever listens.'",
            "difficulty": "hard",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+XL"},
            "failure_effects": {"health": -20, "stress": 20},
            "sets": {"flags": ["manor_settled"], "living": "own_place"},
            "failure_sets": {"flags": ["-manor_heir"]},
            "deadly": "Out-stubborned by a haunted house",
        },
    ],
}
