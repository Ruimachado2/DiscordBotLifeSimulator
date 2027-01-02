# The Magpie Exchange

EVENT = {
    "id": "pet_magpie_trade",
    "title": "The Magpie Exchange",
    "description": "A magpie has left a bottle cap on your windowsill and is now looking hard at your teaspoon.",
    "options": [
        {
            "label": "Trade the teaspoon",
            "description": "A deal is a deal.",
            "critical_success": "By Friday it has paid you with a gold ring and three coins.",
            "success": "It brings a shiny button the next day.",
            "mild_success": "It takes the spoon and leaves half a button.",
            "mild_failure": "It takes the spoon and that's that.",
            "failure": "It comes back for the rest of the set.",
            "critical_failure": "It trades your spoon to someone else, you're accused of starting it, and you pay to settle the matter.",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Haggle",
            "description": "Offer foil.",
            "critical_success": "You drive such a hard bargain that it adds a lost banknote to finish the deal.",
            "success": "It accepts a ball of foil with a nod.",
            "mild_success": "It accepts the foil and keeps staring.",
            "mild_failure": "It rejects the foil.",
            "failure": "It pecks your knuckle.",
            "critical_failure": "It brings its family, and they're all lawyers about it.",
            "effects": {
                "intelligence": "+S",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": "-XS",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
        },
        {
            "label": "Follow it to the nest",
            "description": "Up the tree.",
            "critical_success": "The nest is full of treasure. Some has no owner to be found, and some is very much yours to keep.",
            "success": "You recover your neighbour's missing key and are thanked warmly.",
            "mild_success": "You get near enough to see a lot of bottle caps.",
            "mild_failure": "The branch creaks and you retreat.",
            "failure": "You slide down the trunk, stomach first.",
            "deadly": "Fell from a magpie's tree into a neighbour's cold frame",
            "critical_failure": "The branch snaps just as you reach the nest, and you go head first through the neighbour's glass plant box. The magpie goes through your pockets before the ambulance arrives, far too late.",
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -25,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "standing": {
                "success": {
                    "neighbours": "+1",
                },
                "critical_failure": {
                    "neighbours": "-1",
                },
            },
            "difficulty": "hard",
            "checks": {
                "fitness": 1,
            },
        },
        {
            "label": "Shut the window",
            "description": "No business today.",
            "critical_success": "It leaves a whole banknote wedged in the frame, as a gesture.",
            "success": "It shrugs, in its way, and goes.",
            "mild_success": "It taps for a while.",
            "mild_failure": "It taps all morning.",
            "failure": "It gets in through the other window.",
            "critical_failure": "It tells every magpie, and your washing is never safe again.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
