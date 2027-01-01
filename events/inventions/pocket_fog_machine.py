# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_fogging_back [inventions/fogging_back.py]: spook_the_neighbours (in 3 to 8 days)
# --- End of story links ---

# The Pocket Fog Machine

EVENT = {
    "id": "invent_pocket_fog_machine",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Pocket Fog Machine",
    "description": (
        "You have built a fog machine the size of a satsuma. Press the button and it "
        "produces a cloud of thick white fog that lasts exactly four minutes and smells "
        "faintly of lavender and toast.\n\n"
        "The idea was to disappear from awkward moments. Nobody has told you that you "
        "can still be heard."
    ),
    "options": [
        {
            "label": "Escape an awkward chat",
            "description": "Press the button and slip away.",
            "critical_success": "The fog is dramatic and perfectly timed. You vanish and your reputation as a mysterious person grows.",
            "success": "You press the button mid-sentence and sidestep a very long story about gutters. Wonderful.",
            "mild_success": "The fog works, but the person follows the sound of your coughing and finishes the story anyway.",
            "mild_failure": "The fog goes the wrong way and you are the only one fogged in. The gutter man continues.",
            "failure": "You fog yourself in, then walk into a wall. The gutter man helps you out and tells you the rest.",
            "critical_failure": "You set off the fog beside a smoke alarm. The whole building evacuates and you are named as the cause.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "You press the button while {neighbour} is on gutter number three. Wonderful.",
                    "failure": "You fog yourself in and walk straight into {neighbour}, who simply starts again from the beginning.",
                    "critical_failure": "{neighbour} has a torch ready. They've seen this sort of thing before.",
                }
            ],
            "critical_failure_effects": {"social": -30, "stress": 25},
        },
        {
            "label": "Spook the neighbours",
            "description": "A mild haunting for fun.",
            "critical_success": "Your neighbours believe in a friendly ghost, and now leave you cake for it. You feel guilty, but not too guilty.",
            "success": "The garden fog and a bit of wailing gets a lovely scream from next door. Everyone laughs after.",
            "mild_success": "One neighbour jumps, another says 'nice fog' and goes back inside.",
            "mild_failure": "The fog drifts into the neighbour's barbecue and ruins the sausages. You give them a bag of ice by way of apology.",
            "failure": "The neighbour calls the fire brigade. You explain a fog machine to a very tired firefighter.",
            "critical_failure": "Your fog drifts through the open window of the vicar's tea party, and everyone assumes the worst.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {
                "critical_failure": {"neighbours": "-1"},
                "failure": {"neighbours": "-1"},
                "mild_failure": {"neighbours": "-1"},
            },
            "text_variants": [
                {
                    "conditions": {"flags": ["demon_haunting"]},
                    "success": "Pib stands in the fog in his full horns. Next door screams beautifully and he has never been so happy.",
                    "failure": "Pib adds smoke of his own. The neighbours call the fire brigade, and he waves at them from your chimney.",
                    "mild_success": "One small scream, mostly at Pib's apron.",
                }
            ],
        },
        {
            "label": "Use it at the dentist",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "neighbour_shed_nightclub"}]},
                    "success": "The dentist is Mr Huxley of MOLAR, back for one shift. Fog is what he's used to, and he drills to the beat.",
                    "failure": "Mr Huxley of MOLAR is covering today. He mistakes the fog for club night and turns on the strobe. The alarm goes off and you are fined.",
                }
            ],
            "description": "You can't see the drill in fog.",
            "critical_success": "The fog calms you so thoroughly that you doze off, and the dentist praises you for being 'the calmest patient ever'.",
            "success": "You hide in lavender fog and barely notice the appointment. The dentist is nonplussed but fine.",
            "mild_success": "It helps a bit, though the dentist asks you to stop. The lavender is nice though.",
            "mild_failure": "The dentist opens a window and the fog drifts into the waiting room. People ask questions.",
            "failure": "The fog sets off the dentist's alarm. The appointment is rearranged and you are fined for a 'fog incident'.",
            "critical_failure": "You press the button in the chair and the dentist panics. A cup of mouthwash is thrown. It's not good.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "health": "+XS"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Sell it at the market",
            "description": "Every shy person needs one.",
            "critical_success": "Shy people queue around the block. A theatre company orders fifty and you are a hero to introverts.",
            "success": "You sell a handful at a good price. Buyers walk away looking relieved.",
            "mild_success": "You sell two, one to a magician who wants to know how it works. You cannot say.",
            "mild_failure": "The demo fogs up the entire stall and nobody can see the price list. They leave.",
            "failure": "A trader on the next stall is furious because his fruit has gone soggy and smells of toast.",
            "critical_failure": "The demo fogs the whole market. A stampede of confused shoppers knocks over three stalls, all of which you must pay for.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "social": "+XS"},
            "failure_effects": {"money": "-S"},
            "money_lost": {"critical_failure": -220},
        },
        {
            "label": "Vanish from Gary",
            "description": "He's by the bins with a notebook.",
            "critical_failure": "The fog clears and you're holding his hand. He prints it as a secret engagement.",
            "failure": "He photographs the fog. 'ROYAL SMOKE SCREEN', says the leaflet.",
            "mild_failure": "You get away, minus one shoe, which he bags as evidence.",
            "mild_success": "He loses you somewhere near the post box.",
            "success": "You're gone before he finishes his question. A blissful, unbothered day.",
            "critical_success": "He follows the wrong patch of fog for a week and pays a bounty to a lamp post. You collect it.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "stress": "-L",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "cast": {
                    "reporter": "met",
                },
            },
        },
    ],
}
