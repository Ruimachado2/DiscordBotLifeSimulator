# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   household_the_hunters [vampire_household/household_the_hunters.py]: any option except take_the_guilds_side (in 1 to 2 days)
# Always books:
#   household_the_book_by_the_door [vampire_household/household_the_book_by_the_door.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# By Invitation, part five: the Guild comes back after dark. A truce sets
# household_truce, which gives a second way to be accepted at the end.

EVENT = {
    "id": "household_the_long_night",
    "title": "The Siege of Sallow House",
    "description": "The Guild is back, after sunset this time, with a ladder, a garlic press and a van with a loudspeaker. Lady Sallow is in her second-best cape. Mr Hobday is holding a warming pan.\n\n'Sixty-one years,' he says, 'and I've never seen them bring the big ladder.' Everyone looks at you.",
    "once": True,
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human"},
    "after": [
        {"event": "household_the_hunters", "option": "not_receiving", "in_days": [1, 2]},
        {"event": "household_the_hunters", "option": "ask_for_paperwork", "in_days": [1, 2]},
        {"event": "household_the_hunters", "option": "read_the_receipts", "in_days": [1, 2]},
    ],
    "options": [
        {
            "label": "Go out and talk terms",
            "key": "talk_terms",
            "description": "Somebody has to mention the hat.",
            "critical_success": "You get the hat returned, the van moved and a signed peace with a wax seal. Both sides want you at Christmas.",
            "success": "After two hours on the lawn you have a truce: no ladders, and the hat on alternate years.",
            "mild_success": "A truce of sorts, until Easter. It's written on a paper bag, but it counts.",
            "mild_failure": "You talk until your voice goes. They leave out of boredom, having agreed to nothing.",
            "failure": "You're hit by a flying garlic bulb halfway through your opening remarks.",
            "critical_failure": "You're taken as a hostage and swapped back for the hat. Nobody is sure who got the better deal.",
            "text_variants": [
                {
                    "conditions": {"flags": ["household_defended"]},
                    "success": "'It's the one from the doorstep,' says the clipboard, with respect. You have your truce inside the hour.",
                    "failure": "'It's the one from the doorstep,' says the clipboard, and throws the first garlic bulb personally.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "sets": {"flags": ["household_truce"]},
        },
        {
            "label": "Hold the door until dawn",
            "key": "hold_the_door",
            "description": "They have to go to work in the morning.",
            "critical_success": "You hold the door, the windows and the coal hatch shut. At dawn the Guild asks for a truce, and a cup of tea.",
            "success": "Morning comes, and they've had enough. They push a note under the door offering a truce.",
            "mild_success": "You hold out, only just, and they agree to stay away till spring.",
            "mild_failure": "You hold the front door splendidly. They use the back.",
            "failure": "The ladder goes through a window. You spend the night sweeping up and pay for the glass.",
            "critical_failure": "The loudspeaker wakes the whole street, who blame the house and whoever's answering its door.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+M"},
            "money_lost": {"failure": "-S"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
            "sets": {"flags": ["household_truce"]},
        },
        {
            "label": "Invite them in as guests",
            "key": "invite_them_in_as_guests",
            "description": "A guest let in is a guest looked after. It works both ways.",
            "conditions": {"flags": ["household_manners"]},
            "critical_success": "By the rules, a guest can't raise a hand against the house. They stay till dawn playing cards, and sign a peace on the way out.",
            "success": "Once they've had supper it would be terribly rude to stake anyone. They know it. You have a truce.",
            "mild_success": "They're stuck with their manners until the washing up is done, and agree to a truce to get away from it.",
            "mild_failure": "They wipe their feet, eat everything and promise nothing.",
            "failure": "One guest has no manners whatsoever. He pockets the spoons.",
            "critical_failure": "They mistake supper for a surrender and take the silver with them.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["household_truce"]},
        },
        {
            "label": "Turn the hose on them",
            "description": "It isn't in the rules, but neither is a ladder.",
            "critical_success": "One magnificent spray. The Guild goes home in soaking wet leather and doesn't come back all year.",
            "success": "They retreat, dripping. Her ladyship applauds from an upstairs window.",
            "mild_success": "Most of them retreat. The clipboard has a waterproof cover and stays.",
            "mild_failure": "The hose kinks, then unkinks into your own face.",
            "failure": "The hose soaks Lady Sallow, who has come out to watch.",
            "critical_failure": "You drench next door's washing, their cat and their open window. The Guild helps them write the complaint.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"social": -30},
        },
    ],
}
