# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   household_etiquette [vampire_household/household_etiquette.py]: any option (in 1 to 2 days)
# May book:
#   household_the_long_night [vampire_household/household_the_long_night.py]: any option except take_the_guilds_side (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# By Invitation, part four: the feud with the Vampire Hunters' Guild. Seeing
# them off sets household_defended. Taking their side ends the story.

EVENT = {
    "id": "household_the_hunters",
    "title": "Noon on the Doorstep",
    "description": "The household is asleep, and there's a knock. It's the Vampire Hunters' Guild: long leather coats, a bag of garlic and a man with a clipboard, all squinting in the sunshine.\n\nThe Guild and Sallow House have been at it since 1809, over a hat. 'You're the new human,' says the clipboard. 'Going to let us in, are you?'",
    "once": True,
    "faction": "vampires",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"form": "human"},
    "after": {"event": "household_etiquette", "in_days": [1, 2]},
    "options": [
        {
            "label": "Say the house is not receiving",
            "key": "not_receiving",
            "description": "Firmly, with your foot behind the door.",
            "critical_success": "You say it with such grandeur that they take their hats off and apologise for calling.",
            "success": "'Not receiving,' you say, and shut the door with a lovely clunk. They go to lunch.",
            "mild_success": "They leave, but only after you've lent them a tin opener.",
            "mild_failure": "They say they'll wait, and they do, on your deckchair, until it gets chilly.",
            "failure": "The clipboard gets a foot in the door and takes notes on the hall before you can shift him.",
            "critical_failure": "They push past and open every curtain. Her ladyship is found under the stairs in a tea cosy.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": -15},
            "sets": {"flags": ["household_defended"]},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Ask to see their paperwork",
            "key": "ask_for_paperwork",
            "description": "Nobody hunts in this town without a form.",
            "critical_success": "Their permit ran out in 1974. You report it, and the council is thrilled to have something to do.",
            "success": "They've filled in the pink one, not the blue one. They trudge off to queue.",
            "mild_success": "Their forms are in order, but finding them takes until teatime, when they've all got somewhere to be.",
            "mild_failure": "Their forms are perfect. You read them very slowly, and they leave one in disgust.",
            "failure": "Their permit covers 'the premises and any new staff'. That's you. You're chased round the garden.",
            "critical_failure": "You ring the council to check, and the council turns up and fines the house for its gargoyle.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
            "sets": {"flags": ["household_defended"]},
        },
        {
            "label": "Read them the errand receipts",
            "key": "read_the_receipts",
            "description": "Proof that this house is nothing but a quiet customer.",
            "conditions": {"flags": ["household_reliable"]},
            "critical_success": "Capes cleaned, book returned, soil paid for. The clipboard is so moved by the filing that he asks to see your system.",
            "success": "A house with receipts like these can't be a menace. They cross it off for the season.",
            "mild_success": "They agree it's all very tidy, and leave, muttering.",
            "mild_failure": "They want to know why one household needs that much soil. You say marrows.",
            "failure": "The clipboard reads the receipts back and underlines 'capes'.",
            "critical_failure": "One receipt is for a coffin, king size. They come in to measure.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["household_defended"]},
        },
        {
            "label": "Open the door to the Guild",
            "key": "take_the_guilds_side",
            "description": "You're on the side of daylight. This ends your time with the household.",
            "critical_success": "The Guild only wanted the hat back. You find it in the umbrella stand, the feud ends over sandwiches and you go home a free human.",
            "success": "You let them in, hand over the keys and walk home in the sunshine. Sallow House will not be writing again.",
            "mild_success": "You hand over the keys. The Guild finds nobody, eats the seed cake and you go home feeling a bit of a heel.",
            "mild_failure": "The Guild gets lost in the cellars and blames you. So does everyone else. You go home.",
            "failure": "Her ladyship wakes, looks at you and says nothing. You'll remember that look. You go home.",
            "critical_failure": "The floorboards give way and take the whole Guild with them. The Guild land on the sofa. You miss it, and find out how many cellars the house has.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-M"},
            "choice_sets": {
                "flags": ["-household_reliable", "-household_manners"],
                "rep": {"vampires": "-2"},
            },
            "deadly": "Went through the floor of Sallow House",
        },
    ],
}
