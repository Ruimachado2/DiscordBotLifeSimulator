# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_gull_remembers [seaside/gull_remembers.py]: chase on a loss (in 3 days)
# --- End of story links ---

# A Gull With a Grievance

EVENT = {
    "id": "sea_gull_grievance",
    "title": "A Gull With a Grievance",
    "description": (
        "You have just unwrapped a hot bag of chips on the promenade. A very large gull lands beside you, "
        "looks at the chips and then, for a long while, at you."
    ),
    "options": [
        {
            "label": "Chase it off",
            "description": "Flap your coat. Be bigger.",
            "key": "chase",
            "critical_success": "The gull flies away, ashamed, and a row of pensioners applaud you from a shelter.",
            "success": "It goes. You eat every chip in triumph.",
            "mild_success": "It goes, taking one chip just to make a point.",
            "mild_failure": "It hops just out of reach and you lose half the bag flapping.",
            "failure": "It takes the whole bag and gives you a look you will not forget.",
            "critical_failure": "It brings friends. You lose the chips, a shoe and the respect of the promenade.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_gull_remembers",
                                "option": "stare_it_down",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "The gull recognises the person who out-stared one of its own, and leaves at once.",
                    "failure": "It has heard you are good at staring. It takes the whole bag without looking at you once.",
                }
            ],
        },
        {
            "label": "Offer one chip",
            "description": "Make peace.",
            "critical_success": "The gull accepts and guards you all afternoon like a small, furious butler.",
            "success": "One chip, one nod, peace.",
            "mild_success": "It takes the chip and hangs about hopefully.",
            "mild_failure": "It wanted the long one. You ate the long one.",
            "failure": "Word spreads. You are now feeding nine of them.",
            "critical_failure": "It takes the chip, the bag and the end of your finger.",
            "critical_failure_effects": {"health": -20},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_gull_remembers",
                                "option": "apologise_properly",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It is the gull you made your peace with. One chip, one nod, old friends.",
                    "failure": "It is the gull you apologised to, and it has told eight others how generous you are.",
                }
            ],
        },
        {
            "label": "Eat them all at once",
            "conduct": "selfish",
            "description": "It can't steal what you've swallowed.",
            "critical_success": "Gone in seven seconds. A man from the chip shop is so impressed that he offers you a free bag.",
            "success": "You win, hot-mouthed and full.",
            "mild_success": "You manage most before your eyes start streaming.",
            "mild_failure": "Too hot. You do an open-mouthed dance while the gull helps itself.",
            "failure": "A chip goes down the wrong way and the gull waits politely for the rest.",
            "critical_failure": "You burn the roof of your mouth so badly you speak like a kettle all day.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Use your friendship with the crab",
            "key": "invoke_your_friendship_with_the_crab",
            "description": "You know someone in the rock pool.",
            "conditions": {
                "happened": [{"event": "sea_crab_in_charge", "option": "swear", "outcome": "win"}]
            },
            "critical_success": "A column of crabs marches up the promenade and the gull apologises.",
            "success": "You say the crab's name. The gull changes its mind.",
            "mild_success": "One small crab arrives. The gull is mildly put off.",
            "mild_failure": "Your friend is busy with the tide.",
            "failure": "The gull has no respect for a crab in a bottle cap.",
            "critical_failure": "The gull has been at war with that pool for years.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
