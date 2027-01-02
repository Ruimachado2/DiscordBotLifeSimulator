# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   hench_nans_thank_you [henchperson/hench_nans_thank_you.py]: any option except say_no_you_need_them_thursday on a win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# The henchperson (engine/henchperson.py) has a life outside work, apparently.

EVENT = {
    "id": "hench_nans_birthday",
    "title": "{hench} Needs Thursday Off",
    "description": (
        "{hench} hands you a request form, filled in three times in three colours of "
        "pen. Their nan is turning a hundred on Thursday, and there will be a cake "
        "shaped like a lighthouse.\n\n"
        "'I'd never ask normally,' says {hench}, who asked last week about a parcel."
    ),
    "conditions": {"flags": ["has_henchperson"]},
    "once": True,
    "options": [
        {
            "label": "Give them the day, with a card",
            "description": "A hundred is a big number. Sign it from both of you.",
            "critical_success": "{hench} reads the card out loud to the whole party. Their nan sends back a jar of pickled onions and a note: 'Look after my grandchild.' Much more loyal.",
            "success": "{hench} has a lovely day and comes back very happy, with cake for you in a napkin. More loyal.",
            "mild_success": "{hench} has the day off and brings back a slightly squashed bit of cake. More loyal.",
            "mild_failure": "You spell their nan's name wrong in the card. {hench} goes quiet. Less loyal.",
            "failure": "You sign the card 'From your grandchild's boss, who pays them'. {hench} is very embarrassed. Less loyal.",
            "critical_failure": "You accidentally give {hench} a sympathy card. Their nan is very much alive and very much offended. Less loyal.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Invite yourself to the party",
            "description": "You've never met a hundred-year-old. You'd like to.",
            "critical_success": "You dance with {hench}'s nan, win the raffle and are asked to come back next year. {hench} has never been prouder to work for you. More loyal.",
            "success": "The party is wonderful. Nan tells you stories about the war, a different war each time. {hench} is touched you came. More loyal.",
            "mild_success": "You stand by the buffet a lot, but {hench}'s family are kind. More loyal.",
            "mild_failure": "You tell the family what {hench} actually does for a living. Nobody knew. Less loyal.",
            "failure": "You blow out the candles before Nan can. All hundred of them. Less loyal.",
            "critical_failure": "You lean on the lighthouse cake. It collapses like a real lighthouse in a storm. Nan cries. {hench} won't look at you. Less loyal.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Say no, you need them Thursday",
            "description": "Thursday could be a very dangerous day. You never know.",
            "critical_success": "Thursday turns out to be genuinely dangerous: a runaway wheelie bin. {hench} saves you and agrees you were right to keep them.",
            "success": "{hench} sulks a bit but phones their nan instead. She seems fine about it.",
            "mild_success": "{hench} stays, but spends all Thursday writing a very long birthday text.",
            "mild_failure": "Nothing happens all Thursday. {hench} notices. Less loyal.",
            "failure": "{hench} spends Thursday staring at you and sighing loudly at every clock. Less loyal.",
            "critical_failure": "{hench}'s whole family turns up on your doorstep with the cake and sings at you until you feel terrible. Less loyal.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Send a singing telegram",
            "description": "A man dressed as a lighthouse. Singing.",
            "critical_success": "The singing lighthouse is a smash. Nan joins in. It ends up on the local news, and {hench} tells everyone it was your idea. More loyal.",
            "success": "The lighthouse sings beautifully and Nan claps along. {hench} is very pleased. More loyal.",
            "mild_success": "The lighthouse forgets the second verse, but Nan doesn't mind. More loyal.",
            "mild_failure": "The lighthouse goes to the wrong house. A different nan has a lovely surprise. {hench} is less impressed.",
            "failure": "The lighthouse is late, drunk and gets the name wrong. Less loyal.",
            "critical_failure": "The lighthouse's lamp sets off the smoke alarms and the party is evacuated. Nan is carried out in her chair. Less loyal.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_microphone",
                                "option": "belt_out_a_power_ballad",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You lend the lighthouse your karaoke ballad. Nan claps along and {hench} is very pleased. More loyal.",
                },
            ],
        },
    ],
}
