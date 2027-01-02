# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_gazebo_warden [village_fete/gazebo_warden.py]: grab_a_leg on a win (in 4 to 10 days)
# --- End of story links ---

# The Gazebo Takes Flight

EVENT = {
    "id": "fete_runaway_gazebo",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "weight": 0.7,
    "title": "The Gazebo Takes Flight",
    "description": "A gust of wind gets under the tea gazebo and it rises grandly into the air, with the urn's long power cable hanging below. It is heading for the coconut stall.",
    "options": [
        {
            "label": "Grab a leg",
            "description": "Hold on, to save the tea.",
            "critical_success": "You ride it down like a parachutist, landing without spilling a cup. People will tell this story for many years.",
            "success": "You drag it to earth. Free teas for you, for ever.",
            "mild_success": "You bring it down, on top of the second-hand books.",
            "mild_failure": "You're lifted a short way and deposited in the nettles.",
            "failure": "It takes you over the hedge and into a very deep cow pat.",
            "critical_failure": "You and the gazebo are last seen heading east.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -25},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "deadly": "Held on to the gazebo. Gazebo had plans.",
            "sets": {"rep": {"neighbours": "+1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["ball_and_chain"]},
                    "success": "Grizelda's iron ball makes a superb anchor. The gazebo gives up at once. Free teas for you, for ever.",
                    "failure": "The gazebo takes you, ball, chain and all, over the hedge into a very deep cow pat.",
                }
            ],
        },
        {
            "label": "Rescue the urn",
            "description": "First things first.",
            "critical_success": "You save the urn, the biscuits and the cash box. The tea ladies give you a share and a blessing.",
            "success": "The tea is safe. Everyone stays happy.",
            "mild_success": "You save the urn but wear some of it.",
            "mild_failure": "You save an empty urn. The full one was the other one.",
            "failure": "You trip on the lead and take the trestle with you.",
            "critical_failure": "Forty cups, one urn and you, all over the lady mayor.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1, "stress": -1},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Watch it go",
            "description": "Some things must be free.",
            "critical_success": "You wave. It circles back, lands perfectly in its original spot and everyone assumes you did that.",
            "success": "A beautiful sight. You feel oddly at peace.",
            "mild_success": "Lovely to watch, until a peg lands in your ice cream.",
            "mild_failure": "People ask why you just stood there.",
            "failure": "The gazebo turns round and comes for you specifically.",
            "critical_failure": "You're found to have been the one who didn't peg it down. You've never seen a peg in your life.",
            "effects": {"stress": "-M"},
            "checks": {"happiness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Call the whole street",
            "description": "Everybody grab a leg.",
            "critical_success": "They work together like soldiers in a war. The gazebo is down and pegged before the urn even notices.",
            "success": "Ten neighbours, ten hands, one gazebo, safely landed.",
            "mild_success": "Between them they bring it down, a bit bent.",
            "mild_failure": "Six of them hold on and are dragged, politely, to the coconut shy.",
            "failure": "They wait for you to show them how. It's gone.",
            "critical_failure": "They all grab the same leg, and the gazebo flies off with the top of your trousers.",
            "key": "member_muster_the_street",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
