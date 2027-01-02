# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_ex_neighbour_washing [cast/ex_neighbour_washing.py]: say_goodbye_for_good on extreme failure (in 1 to 3 days), if its conditions hold
# --- End of story links ---

# The ex comes back (a partner who left becomes the ex).

EVENT = {
    "id": "cast_ex_returns",
    "title": "The Ex Is Back",
    "description": (
        "You're in the supermarket queue when you hear a familiar laugh. It's {ex}. "
        "Your ex. They're buying exactly the same things as you, and they've seen you.\n\n"
        "They're walking over, holding a pineapple like it's a peace offering."
    ),
    "conditions": {"cast": {"ex": "met"}},
    "weight": 2,
    "options": [
        {
            "label": "Sort things out",
            "key": "clear_the_air",
            "description": "Grown-ups can be friends. Probably.",
            "critical_success": "You talk in the car park for an hour. You laugh about the old days, apologise for the bad ones and part as something a bit more than friends. You feel much lighter, and also like you have a new problem.",
            "success": "You and {ex} have a proper chat. No drama, no tears. You wave goodbye and mean it.",
            "mild_success": "It's awkward, but kind. {ex} gives you the pineapple. You're not sure why, but you keep it.",
            "mild_failure": "You start to sort things out and end up arguing about who kept the good saucepan.",
            "failure": "Every old argument comes back at once, in the queue, in front of everyone. The cashier has to ask you to move on.",
            "critical_failure": "You argue so loudly that the whole supermarket takes sides. Security escort you both out, separately.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"ex": "+3"}},
            "failure_sets": {"cast": {"ex": "-2"}},
            "critical_success_sets": {"lovers": "+1"},
        },
        {
            "label": "Hide in the freezer aisle",
            "description": "Behind the peas. They'll never know.",
            "critical_success": "You hide so well that a staff member restocks around you. {ex} gives up and leaves. You emerge cold and victorious.",
            "success": "{ex} walks right past you. You're safe, and very cold.",
            "mild_success": "{ex} doesn't find you, but you have to stay there so long you buy six bags of peas to look natural.",
            "mild_failure": "{ex} finds you behind the peas and says 'hello' very slowly. You say 'oh, hi!' like a liar.",
            "failure": "You knock over a tower of fish fingers. {ex} and twenty shoppers watch you crawl out.",
            "critical_failure": "You get stuck in the chest freezer. {ex} has to help get you out. They don't stop laughing for a long time.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Show off your amazing new life",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["manor_settled"],
                        "cast": {
                            "ex": "met",
                        },
                    },
                    "success": "You tell {ex} you have a big country house, forty rooms and a moat. All true. You walk out feeling twelve feet tall.",
                    "failure": "You say you have a big house with a moat. {ex} laughs for a full minute. It's true, and it sounds the silliest of all.",
                },
            ],
            "description": "Lie, if needed.",
            "critical_success": "You describe a life so amazing that {ex} looks really jealous. It's mostly true, and the bits that aren't sound true.",
            "success": "You tell {ex} you're doing brilliantly. They seem impressed. You walk out feeling ten feet tall.",
            "mild_success": "You talk yourself up a bit too much. {ex} says 'wow, a yacht?' and you have to keep the yacht story going.",
            "mild_failure": "Your trolley says 'microwave meals for one'. {ex} looks at it, then at you, very kindly.",
            "failure": "You claim to run a business, and {ex} asks for a business card. You give them a coupon for yoghurt.",
            "critical_failure": "Your card is declined at the till, right after the yacht story. {ex} offers to pay. You let them.",
            "checks": {"social": 1, "money": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"cast": {"ex": "-1"}},
            "failure_sets": {"cast": {"ex": "+1"}},
        },
        {
            "label": "Say goodbye for good",
            "description": "Some doors should stay closed.",
            "critical_success": "You say a warm, final goodbye. {ex} smiles and nods. On the walk home, you realise you've finally let go. It's wonderful.",
            "success": "You tell {ex} you wish them well, but you're done. It's sad, and right.",
            "mild_success": "You say goodbye. It's a bit stiff, but it's done. You eat the whole pineapple on the bus home.",
            "mild_failure": "You say goodbye, then bump into {ex} in three more aisles. Goodbye. Goodbye. Goodbye.",
            "failure": "You say goodbye, and {ex} says 'see you Thursday?'. They have joined your library.",
            "critical_failure": "You say goodbye forever. {ex} has just moved in next door.",
            "checks": {"stress": -1, "happiness": 1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"ex": "gone"}, "flags": ["-ex_neighbour"]},
            "critical_failure_sets": {"flags": ["ex_neighbour"]},
        },
    ],
}
