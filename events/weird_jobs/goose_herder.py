# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   job_margaret_visits [weird_jobs/margaret_visits.py]: earn_margaret_s_respect on a win (in 6 to 16 days), if its conditions hold
# --- End of story links ---

# The Town Goose Herder

EVENT = {
    "id": "job_goose_herder",
    "faction": "geese",
    "stages": ["young_adult", "adult"],
    "title": "The Town Goose Herder",
    "description": (
        "A local farmer needs someone to walk her forty geese from the field to the "
        "market every morning, through the high street, past the bank and over the "
        "bypass. The last herder 'moved to Wales and changed his name'.\n\n"
        "The lead goose has one bright yellow feather sticking up from the top of her head. She is in charge, not you."
    ),
    "options": [
        {
            "label": "Earn the lead goose's respect",
            "key": "earn_margaret_s_respect",
            "description": "Bow. Offer her a lettuce. Listen.",
            "critical_success": "The yellow feather dips. She accepts you as an equal. The flock marches behind you like a band. People line the streets to watch.",
            "success": "She honks her approval and the geese follow you to market in a neat line. The farmer pays you double, and the wild geese hear of it and let old grudges lie.",
            "mild_success": "She tolerates you. The geese reach market, though three of them stop for a coffee on the way.",
            "mild_failure": "She eats your lettuce and leads the flock into the bank. They open a joint account.",
            "failure": "She takes your lettuce, your hat and your dignity. The geese go to market without you.",
            "critical_failure": "The yellow feather stages a coup. The geese herd you to market and try to sell you. The bidding starts low.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "sets": {"flags": ["-wanted_geese"]},
        },
        {
            "label": "Use a sheepdog",
            "description": "Borrow the farmer's dog, Kevin.",
            "critical_success": "Kevin is a genius. He herds the geese, waves to children and files the paperwork. You get the credit.",
            "success": "Kevin rounds them up beautifully. You walk behind with a stick, looking very professional.",
            "mild_success": "Kevin herds the geese fine, but also herds two pensioners and a postman into the market.",
            "mild_failure": "Kevin is terrified of geese. You spend the morning carrying Kevin.",
            "failure": "The geese herd Kevin. Kevin herds you. Nobody reaches the market.",
            "critical_failure": "Kevin joins the geese. He refuses to come home. He's learning to honk.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Take the scenic route",
            "description": "Through the park. The geese deserve nice things.",
            "critical_success": "The geese are so relaxed and happy they lay golden-looking eggs. They're just eggs, but the market sells them for a fortune.",
            "success": "A lovely morning walk through the park. The geese are calm, you're calm and the farmer gives you a tip.",
            "mild_success": "Pleasant, but the geese stop to bully every duck in the pond. You're late, but serene.",
            "mild_failure": "The geese discover the boating lake and refuse to leave. You hire a pedalo to chase them.",
            "failure": "The geese spot a wedding in the park and take part, uninvited. You're in all the photos.",
            "critical_failure": "The geese claim the park as their kingdom. The council now sends its letters to the goose with the yellow feather.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M", "fitness": "+S"},
            "money_gained": {"success": "+XS", "critical_success": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Lead them across the bypass",
            "description": "It's quicker. Much quicker. Much busier.",
            "critical_success": "Traffic stops in awe as you march forty geese across four lanes. Lorry drivers salute. You become a local hero.",
            "success": "A lorry driver stops and waves you across. The geese reach the market in record time.",
            "mild_success": "You make it across with all forty geese, one sandal and a fresh appreciation of being alive.",
            "mild_failure": "The lead goose stops in the middle lane to argue with a van. You have to drag her across by her dignity.",
            "failure": "A caravan clips your elbow and the geese scatter across three counties. You limp after them all day.",
            "critical_failure": "The yellow feather makes it across. You don't. She doesn't look back.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"money": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Herded geese across the dual carriageway at rush hour",
        },
        {
            "label": "Put on the Crown of the Goose King",
            "description": "Let's see her argue with that.",
            "critical_success": "The yellow feather bows. Forty geese march to market in step and the farmer pays you treble, speechless.",
            "success": "They bow and follow you to market in perfect single file.",
            "mild_success": "They follow, though the lead goose walks very close and keeps looking up.",
            "mild_failure": "The crown slips over your eyes on the high street.",
            "failure": "The lead goose says, with a look, that there are questions about where you got it.",
            "critical_failure": "The whole flock sits down and refuses to move until you give it back. You do not.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "money": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "flags": [
                    "item_goose_crown",
                ],
            },
        },
    ],
}
