# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_wasp_delivery [food_disasters/wasp_return.py]: negotiate on a win (in 4 to 10 days)
# --- End of story links ---

# The Wasp Union

EVENT = {
    "id": "food_wasp_union",
    "title": "The Wasps Have Unionised",
    "description": (
        "You've made a huge pot of homemade strawberry jam. Within minutes, "
        "the wasps from the garden have formed an orderly queue at the "
        "window. Their leader, a large wasp with a tiny clipboard, buzzes "
        "a list of demands.\n\n"
        "Number one is 'all the jam'. Number two is also 'all the jam'."
    ),
    "stages": ["teen", "young_adult", "adult"],
    "options": [
        {
            "label": "Negotiate",
            "description": "Every union wants something. Find out what.",
            "critical_success": "You strike a deal: one spoonful a day for them, and they guard your garden from other wasps. You have never felt safer.",
            "success": "The wasps agree to a share of the jam. A small jar sits on the windowsill. Peace reigns.",
            "mild_success": "A deal is made, but they insist on a jam break every afternoon. In your kitchen.",
            "mild_failure": "Talks drag on for hours. The wasps eat half the jam while you argue.",
            "failure": "The wasps walk out of the talks and straight into your hair.",
            "critical_failure": "The wasps call a general strike and picket your front door. Even the postman won't come near.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You've sat through council meetings. Wasps are easy. A jar on the sill, minutes taken, peace.",
                    "failure": "The wasps discover you're a councillor and add the whole bin collection to their demands.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_slug_delegation",
                                "option": "negotiate_a_treaty",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You have drawn up treaties with slugs. Wasps are easy: one small jar on the sill and peace.",
                    "failure": "You use the terms that worked on slugs. The wasps are deeply insulted, in your hair.",
                },
            ],
        },
        {
            "label": "Fight for the jam",
            "description": "Rolled-up newspaper. Swimming goggles. Courage.",
            "critical_success": "You win the battle of the jam with one swish of the newspaper. The wasps retreat with deep respect. You keep every jar.",
            "success": "After an epic fight across the kitchen you drive them out. The jam is yours.",
            "mild_success": "You win, but get stung twice. The jam tastes of victory and slight swelling.",
            "mild_failure": "Three stings. The wasps get two jars. Nobody wins really.",
            "failure": "You're stung so many times you look like a very surprised balloon.",
            "critical_failure": "The whole nest joins in. You run screaming down the street, jam in hand, a cloud of wasps behind you.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"health": "-L"},
            "deadly": "Refused to share the jam",
        },
        {
            "label": "Give them all the jam",
            "conduct": "kind",
            "description": "Life's too short to argue with wasps.",
            "critical_success": "The wasps are so grateful they pollinate your garden into a paradise. Your tomatoes win a prize.",
            "success": "The wasps take the jam and leave happily. You make another batch the next day in peace.",
            "mild_success": "They take it and go, though one stays behind to 'keep an eye on things'.",
            "mild_failure": "They take the jam and come back the next day for the bread.",
            "failure": "Now they know you'll give in. They're back every day with new demands.",
            "critical_failure": "The wasps move into your kitchen and start charging you rent.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Sell the jam online",
            "description": "Wasp-approved. Put that on the label.",
            "critical_success": "'Wasp-Approved Jam' sells out in a day. You have a whole business by the weekend, with wasp staff.",
            "success": "Your jam sells well online. The wasps seem a bit miffed, but you're doing fine.",
            "mild_success": "A few orders come in, mostly from your mum and your mum's friends.",
            "mild_failure": "Every jar you post arrives with a wasp in it. The reviews are not kind.",
            "failure": "The wasps follow the van. Customers complain. You get a call from Trading Standards.",
            "critical_failure": "The wasps take over the business, leave you on the board as a figurehead and pay you in jam.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "intelligence": "+S", "stress": "+S"},
        },
    ],
}
