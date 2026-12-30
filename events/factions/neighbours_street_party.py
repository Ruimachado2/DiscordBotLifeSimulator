# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_neighbours_street_party [factions/after_faction_neighbours_street_party.py]: run_the_barbecue on a win (in 2 to 8 days)
# --- End of story links ---

# Friendly visit: the neighbours like the character.

EVENT = {
    "id": "faction_neighbours_street_party",
    "title": "The Street Throws You a Party",
    "description": "There's bunting up and down the street and a banner across your house. It says 'OUR FAVOURITE NEIGHBOUR!' in letters made of paper plates.\n\nThe whole street has organised a party. For you.",
    "faction": "neighbours",
    "conditions": {"rep": {"neighbours": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Make a speech",
            "description": "They deserve one.",
            "critical_success": "Your speech is so moving that the man at number 12 cries into his burger. People talk about it for years.",
            "success": "A lovely speech. Everyone cheers. Someone hands you a slice of cake the size of a brick.",
            "mild_success": "Your speech is short and sweet. People clap and go back to their sausages.",
            "mild_failure": "Your speech goes on a bit. The bouncy castle deflates during the third part.",
            "failure": "You thank everybody by name, and forget the woman who organised it all.",
            "critical_failure": "You get the microphone feedback so bad that every dog on the street starts howling.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "elected_councillor",
                        ],
                    },
                    "success": "Councillor or not, you give a speech with no promises in it. The street has never heard anything like it.",
                    "mild_success": "Your speech drifts into bin policy, but they're fond of you.",
                    "failure": "You slip into your campaign speech. Somebody heckles for the goat.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_runaway_gazebo",
                                "option": "grab_a_leg",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You open with the day you brought the gazebo down, though they all saw it. Cheers, and cake the size of a brick.",
                },
            ],
        },
        {
            "label": "Run the barbecue",
            "description": "You were born for the tongs.",
            "critical_success": "The best barbecue the street has ever seen. You're asked to do it every year, forever.",
            "success": "Nobody gets food poisoning and the burgers are great. You're a hero.",
            "mild_success": "The sausages are a bit black, but people are very kind about it.",
            "mild_failure": "You set the bunting on fire. Only a bit.",
            "failure": "You run out of buns after six people. There are forty people.",
            "critical_failure": "A seagull steals every burger at once. Nobody has ever seen anything like it.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Slip away early",
            "description": "All this attention is a lot.",
            "critical_success": "You slip away at the perfect moment and the party carries on happily without you. Everyone thinks you're charmingly modest.",
            "success": "You leave after an hour. Nobody minds: there's cake.",
            "mild_success": "You sneak off, but someone spots you and the whole street waves.",
            "mild_failure": "They notice. They come and knock to check you're all right.",
            "failure": "They notice, and the party moves into your front garden.",
            "critical_failure": "They notice, take offence, and take the banner down.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
