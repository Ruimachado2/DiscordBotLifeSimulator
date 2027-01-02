# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_morris_troupe [relationships/after_rel_morris_troupe.py]: cheer_from_the_front_row on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Morris Troupe

EVENT = {
    "id": "rel_morris_troupe",
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Morris Troupe",
    "description": (
        "{partner} has joined an extreme morris dancing troupe called the "
        "Bells of Doom. They practise at midnight. The sticks are on fire. "
        "Last week someone lost an eyebrow and was promoted.\n\n"
        "Tonight is the big show, and {partner} wants you up there with "
        "them."
    ),
    "options": [
        {
            "label": "Do the flaming sword dance",
            "description": "Bells on. Swords lit. Jump.",
            "critical_success": "You dance through the flames like a legend. The Bells of Doom make you their captain and {partner} has never loved you more.",
            "success": "You nail the sword dance. The crowd goes wild, and {partner} kisses you in front of the whole village.",
            "mild_success": "You get through it, minus your eyebrows. The troupe says that's tradition. {partner} draws them back on.",
            "mild_failure": "You trip on a hanky and set fire to a hay bale. The troupe puts it out by dancing on it.",
            "failure": "A flaming sword catches your trousers. You finish the dance in your underwear, still smoking.",
            "critical_failure": "You morris dance too close to the swords. The bells ring for you one last time.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rel_meet_the_parents",
                                "option": "join_the_dance_off",
                                "outcome": "win",
                                "within_days": 40,
                            }
                        ]
                    },
                    "success": "All that ballroom with {partner}'s parents pays off. You foxtrot through the flaming swords and {partner} has never looked prouder.",
                    "critical_success": "You add a quickstep to the sword dance. The Bells of Doom vote it in for ever, and {partner}'s parents weep into their sequins in the front row.",
                    "mild_failure": "Your ballroom posture holds. Your eyebrows do not entirely.",
                }
            ],
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -25, "happiness": "-S"},
            "deadly": "Morris danced too close to the flaming swords",
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Cheer from the front row",
            "description": "Supportive partner. Safe distance.",
            "critical_success": "You cheer so loudly the Bells of Doom dedicate their finale to you. {partner} glows with pride all week.",
            "success": "{partner} spots you cheering and dances their best ever. You go for chips after, very happy.",
            "mild_success": "You cheer, but a stray stick knocks your hat off. {partner} is thrilled you came anyway.",
            "mild_failure": "You cheer at the wrong moment, during the sacred silent bit. Everyone turns round.",
            "failure": "You fall asleep in the front row. The troupe notices. {partner} notices more.",
            "critical_failure": "A flaming hanky lands in your lap and you run screaming through the middle of the dance. They call it your solo.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Start a rival troupe",
            "description": "The Jingles of Justice. Better hats.",
            "critical_success": "The Jingles of Justice win the county championships. {partner} defects to your troupe, and you marry the two bands in a big dance-off.",
            "success": "Your troupe is a hit. {partner} is annoyed, then proud, then wants to borrow your hats.",
            "mild_success": "Your troupe is small (you and two pensioners) but enthusiastic. {partner} finds it adorable.",
            "mild_failure": "Your troupe's first show clashes with theirs. It turns into a stick fight on the village green.",
            "failure": "The Bells of Doom say it means war. {partner} sleeps at the troupe's hut for a week.",
            "critical_failure": "Your troupe accidentally summons something from the old stone circle. Both troupes have to dance it back.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
        },
        {
            "label": "Hide the bells",
            "description": "No bells, no show. Simple.",
            "critical_success": "Without bells, the troupe takes the night off and {partner} spends a lovely quiet evening with you. They never suspect.",
            "success": "The show is postponed. You and {partner} have a cosy night in. Nobody needs to know.",
            "mild_success": "They dance without bells, very quietly. It's actually rather beautiful.",
            "mild_failure": "The troupe replaces the bells with saucepan lids. It's much, much louder.",
            "failure": "{partner} finds the bells in your sock drawer. The look on their face jingles.",
            "critical_failure": "The troupe finds out it was you and performs a dance of shame on your lawn every night for a month.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Juggle the flaming sticks",
            "description": "On the unicycle, obviously.",
            "conditions": {"experiences": ["juggling"]},
            "critical_success": "You juggle five burning sticks on one wheel. The Bells of Doom kneel. {partner} tells the whole field they saw you first.",
            "success": "Not one stick falls. {partner} tells everyone 'that one's mine'.",
            "mild_success": "You keep them all up, at the cost of one eyebrow.",
            "mild_failure": "A stick lands in the cider tent.",
            "failure": "You ride into the bonfire and dance your way out, smoking.",
            "critical_failure": "The unicycle carries on without you, on fire, towards the village hall.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-M"},
        },
    ],
}
