# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_street_party_bunting [neighbours/after_neighbour_street_party_bunting.py]: suggest_a_compromise on a win (in 2 to 8 days)
#   after_neighbour_street_party_bunting_badly [neighbours/after_neighbour_street_party_bunting_badly.py]: suggest_a_compromise on a loss (in 2 to 8 days)
# --- End of story links ---

# Bunting Disagreement

EVENT = {
    "id": "neighbour_street_party_bunting",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Bunting Disagreement",
    "description": "The street has decided to hold a party for no reason at all, and someone has to put up the bunting, the string of little flags. Two neighbours both think they are in charge of it. One wants red and white. The other wants every colour. Both are holding a ladder.\n\nThe street looks to you. A small child holds up a flag and whispers 'pick one'.",
    "options": [
        {
            "label": "Back red and white",
            "description": "Tasteful. Classic. Slightly boring.",
            "critical_failure": "The red-and-white fan stands up to cheer and falls off a ladder into a hedge. The rainbow side sees everything and does not forget.",
            "failure": "The rainbow neighbour is upset and hangs their own bunting upside down on your fence to annoy you.",
            "mild_failure": "People are not very excited about the bunting. They say it looks 'fine'.",
            "mild_success": "The red-and-white bunting looks smart and the party goes ahead. A few people sigh about the lack of fun.",
            "success": "Your side wins and the street looks lovely. People thank you with sausage rolls.",
            "critical_success": "The street looks so smart that a local paper takes a photo. You are named as 'the brains behind the bunting'.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Back the rainbow",
            "description": "Loud. Joyful. Slightly alarming.",
            "critical_failure": "The rainbow bunting snags a passing lorry and takes a whole fence with it, and you're paying for the fence. The street party now has a lorry guest.",
            "failure": "The colours look so bad against the houses that an old lady asks if there has been an accident.",
            "mild_failure": "The rainbow bunting goes up crooked. It is bright, but it also looks like washing on a line.",
            "mild_success": "The rainbow bunting goes up and the street looks cheerful, if a little like a circus that has lost its tent.",
            "success": "The street glows with colour. Children dance under it and a dog wears a flag as a cape.",
            "critical_success": "The rainbow bunting is such a hit that the whole neighbourhood posts pictures of it. Tourists stop to stare.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Suggest a deal",
            "key": "suggest_a_compromise",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "war_peace",
                        ],
                    },
                    "mild_success": "You remind them you once got a saucer and a street to share bunting. They grumble and share.",
                    "success": "The person who made peace with the planet Grzlx can manage two people with ladders. Done in five minutes.",
                    "critical_success": "You suggest the alien method: perfect triangles, exactly on time. Both neighbours are so amazed that they become friends.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_cake_judge",
                                "option": "give_everybody_a_rosette",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You solved twelve bakers with rosettes for all. Mixed bunting is easy. The two neighbours shake hands.",
                },
            ],
            "description": "Every second flag red, the rest rainbow.",
            "critical_failure": "The compromise pleases nobody. Both sides unite against you and hang the bunting around your front door like a tangle.",
            "failure": "You spend two hours on a chart of flag patterns and the party is cancelled for rain. At least the chart is waterproof.",
            "mild_failure": "The compromise bunting looks a bit odd, but everyone is too tired to argue.",
            "mild_success": "The mixed bunting goes up. Both sides grumble, which means it's a fair deal.",
            "success": "Everyone loves the mixed bunting and the two neighbours shake hands for the first time in ten years.",
            "critical_success": "The mixed bunting is called 'the best thing this street has ever done'. Both neighbours name a flag after you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "social": "+M"},
        },
        {
            "label": "Pretend to be busy",
            "conduct": "shifty",
            "description": "The oldest trick there is.",
            "critical_failure": "You pretend to be on the phone and the phone rings. It's one of them, ringing from six feet away, to ask why you're ignoring the bunting.",
            "failure": "You hide behind a pot plant and are found by the small child, who tells everyone loudly. 'They're in the plant!'",
            "mild_failure": "You get away, but you can hear the arguing from your living room. It is quite loud and rather petty.",
            "mild_success": "You avoid the argument. The bunting is somehow hung without you, which feels like both a loss and a win.",
            "success": "You slip away unnoticed and spend a peaceful afternoon with a book. It's wonderful.",
            "critical_success": "You slip away, miss the argument and come back to find a plate of cake and a note saying 'We saved you some.'",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Distract them with a juggling show",
            "description": "Nobody can argue and watch eggs at once.",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "You ride down the middle of the street juggling both rolls of bunting. It hangs itself. Both neighbours cry and hug, and the street talks about it for years.",
            "success": "The whole street stops arguing to watch. By the time you get off, the bunting is up and nobody cares what colour it is.",
            "mild_success": "They watch for a while, then go back to arguing, though more quietly and with smiles.",
            "mild_failure": "You're good, but not as good as the argument. You lose half your audience to it.",
            "failure": "You drop a cabbage on the sausage rolls. Both neighbours agree for the first time: it was your fault.",
            "critical_failure": "You ride into one ladder, which hits the other ladder. Nobody is hurt, but both neighbours are now stuck up a tree, still arguing.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Make a Chief's ruling on bunting",
            "description": "Both people on ladders wait.",
            "critical_success": "You rule so wisely that the two of them hug, on their ladders, which is quite dangerous and very moving.",
            "success": "Your ruling is followed exactly. The child with the flag salutes.",
            "mild_success": "You rule, they grumble, up it goes.",
            "mild_failure": "Red and white on even days. Somebody draws up a chart.",
            "failure": "Someone says your ruling is wrong before you've finished.",
            "critical_failure": "You rule for beige. The street unites, against you.",
            "key": "member_bunting_ruling",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
