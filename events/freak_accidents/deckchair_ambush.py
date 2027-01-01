# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_deckchair_ambush [freak_accidents/after_freak_deckchair_ambush.py]: return_it_and_demand_a_refund on a loss (in 2 to 8 days)
#   after_freak_deckchair_ambush_well [freak_accidents/after_freak_deckchair_ambush_well.py]: return_it_and_demand_a_refund on a win (in 2 to 8 days)
# --- End of story links ---

# A seaside deckchair that will not let itself be put up.

EVENT = {
    "id": "freak_deckchair_ambush",
    "title": "The Deckchair Fights Back",
    "description": (
        "It's a sunny day on the promenade and {name} has hired a deckchair. It's striped. "
        "It's wooden. It has seventeen hinges, and every one of them has a different idea "
        "about what shape it should be.\n\n"
        "A small crowd has gathered. One man is selling ice creams to them."
    ),
    "options": [
        {
            "label": "Wrestle it into shape",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "Big Winston taught you to respect the hinge. Three reps later it's a chair, and a passing stranger applauds your form.",
                    "failure": "You lift from the knees, as the Gym Chads taught you, and the chair folds you up from the knees.",
                }
            ],
            "description": "You versus the chair. Only one of you sits down today.",
            "critical_success": "With one heroic heave the chair clicks into place. The crowd cheers. A child asks for your autograph.",
            "success": "After ten minutes of grunting, it's a chair. You sit in it with enormous pride.",
            "mild_success": "It's chair-shaped, roughly. You sit in it at a slant, but you're sitting.",
            "mild_failure": "The chair folds up with your fingers in it. You sit on the sand instead, sucking your thumb.",
            "failure": "The chair folds up with you in it and has to be prised open by the lifeguard.",
            "critical_failure": "The chair snaps shut like a crocodile and the tide comes in. When it goes out again there's only the deckchair, looking pleased.",
            "deadly": "Swallowed by a deckchair just before high tide",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -25, "social": "-S"},
        },
        {
            "label": "Ask the crowd for help",
            "text_variants": [
                {
                    "conditions": {"cast": {"reporter": "met"}},
                    "success": "The first to help is {reporter} the reporter, hoping for a royal sitting. He holds a leg, which is all you need.",
                    "failure": "{reporter} the reporter gets there first. By teatime the leaflet says 'THRONE COLLAPSE'.",
                }
            ],
            "description": "Someone must know how these things work.",
            "critical_success": "A retired engineer sets it up in four seconds and buys you an ice cream. New friend!",
            "success": "Three strangers help. Together you build a chair, and a lasting bond.",
            "mild_success": "Someone helps, mostly by pointing. It gets there in the end.",
            "mild_failure": "Everyone tries to help at once. Nobody gets a chair, and two people fall out.",
            "failure": "The crowd films you instead. You're on the local news as 'Deckchair Disaster'.",
            "critical_failure": "The helper gets trapped in the chair instead, and you're blamed.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Sit on a towel like a sensible person",
            "description": "The chair can stay folded and think about what it's done.",
            "critical_success": "You have a perfect day on your towel. The chair, unused, slowly collapses in shame.",
            "success": "A lovely day on the sand. Who needs chairs?",
            "mild_success": "A nice day, if a bit gritty.",
            "mild_failure": "A seagull steals your sandwich. The deckchair seems to laugh.",
            "failure": "Sand gets everywhere. Everywhere.",
            "critical_failure": "The deckchair blows over in the wind and lands on you. It wasn't done with you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Return it and demand a refund",
            "description": "It's faulty. It's clearly faulty.",
            "critical_success": "The attendant refunds you double and gives you a free ice cream for your trouble.",
            "success": "You get your money back. Justice, served by the seaside.",
            "mild_success": "You get half your money back and a lecture about hinges.",
            "mild_failure": "The attendant demonstrates the chair perfectly in one move. You go red and pay again.",
            "failure": "No refund. And now there's a hire fee for 'chair distress'.",
            "critical_failure": "You're banned from the promenade for 'abusing the furniture'.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"money": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Have {hench} assemble it",
            "description": "It's probably in the job somewhere.",
            "conditions": {"flags": ["has_henchperson"]},
            "critical_success": "{hench} assembles it in one motion, then a second one for your drink. The crowd asks for their card.",
            "success": "{hench} gets it standing and holds the dodgy leg all afternoon without complaint.",
            "mild_success": "It's a chair, of a kind. {hench} stands behind it being the back.",
            "mild_failure": "{hench} and the deckchair agree to differ. You sit on the sand.",
            "failure": "{hench} is folded into the deckchair and has to be fished out.",
            "critical_failure": "The deckchair wins. {hench} goes home inside it.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
    ],
}
