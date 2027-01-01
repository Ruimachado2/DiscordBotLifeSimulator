# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_family_dad_barbecue_apron [family_chaos/after_family_dad_barbecue_apron.py]: salute_the_grill_sergeant on a win (in 2 to 8 days)
#   after_family_dad_barbecue_apron_badly [family_chaos/after_family_dad_barbecue_apron_badly.py]: salute_the_grill_sergeant on a loss (in 2 to 8 days)
# --- End of story links ---

# The Barbecue Apron

EVENT = {
    "id": "family_dad_barbecue_apron",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Barbecue Apron",
    "description": (
        "Dad has bought a new apron. It says 'Grill Sergeant', has a medal "
        "sewn on the chest and a pocket for tongs. The barbecue is lit. So "
        "is the patio, slightly, at one corner.\n\n"
        "'Stand back,' says Dad, with a spatula held aloft. 'I am about to "
        "cook the best burgers this family has ever seen.' Nobody is "
        "standing back."
    ),
    "options": [
        {
            "label": "Offer to take over the grill",
            "description": "Tactfully. With a lot of 'Dad, you're the boss'.",
            "critical_success": "You take the spatula while Dad gives a speech and the burgers come out like jewels. Dad tells everyone it was his plan all along.",
            "success": "You flip the burgers while Dad supervises. They're good, and he gets the credit, which is how everyone likes it.",
            "mild_success": "Dad lets you do half. The burgers are fine and his half is a mystery shaped like a hockey puck.",
            "mild_failure": "Dad refuses the offer, loudly, and takes it as an insult to the apron. The burgers are crisp.",
            "failure": "You and Dad both reach for the spatula at once. It flies into the hedge and the sausages go with it.",
            "critical_failure": "In the tussle the barbecue goes over, the gas bottle takes off and you go with it. Dad saves the sausages.",
            "deadly": "Fought Dad for the barbecue tongs and lost to the gas bottle",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "family_reunion_cookoff",
                                "option": "sabotage_the_competition",
                                "outcome": "big_loss",
                            }
                        ]
                    },
                    "failure": "Dad says he saw what you did at the reunion and will not have you near his sausages.",
                },
                {
                    "conditions": {"happened": [{"event": "family_reunion_cookoff"}]},
                    "success": "After the reunion cook-off, one barbecue is a holiday. You flip the burgers while Dad supervises, and he gets the credit.",
                    "mild_success": "You start judging your own burgers out loud. Dad asks you to leave that at the reunion.",
                },
            ],
        },
        {
            "label": "Salute the Grill Sergeant",
            "description": "Support the dream. Stand to attention.",
            "critical_success": "Your salute starts a chain reaction, and by the end the whole family is standing at attention with plates. Dad is moved nearly to tears and serves the best burgers of his life.",
            "success": "Dad cries a little at your salute and the burgers get an extra dose of effort. They're good, and he is a happy man.",
            "mild_success": "Dad salutes back with the spatula and drips fat on your shoe. It's a tender moment, nonetheless.",
            "mild_failure": "Dad takes the salute so seriously that he issues you with orders. You spend an hour carrying plates in formation.",
            "failure": "You salute with the wrong hand and Dad says you are on a charge. The barbecue is not touched until you apologise.",
            "critical_failure": "Your salute knocks the tongs into the coals and Dad has to fish them out with a rake. He puts you on latrine duty, which is the patio.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
        {
            "label": "Quietly order a takeaway",
            "description": "Just in case. Pizza is a backup, not a betrayal.",
            "critical_success": "The pizza arrives at exactly the right moment, as the burgers hit their darkest point. Dad bows to it, and the family cheers a double feast.",
            "success": "The burgers are a bit charred, but the pizza saves the day. Dad pretends he ordered it himself.",
            "mild_success": "The pizza arrives late, and the burgers are cold by then. Nobody minds, and the pizza is eaten on the grass.",
            "mild_failure": "Dad spots the delivery rider and takes it as a betrayal. He eats his burger alone, with dignity.",
            "failure": "The rider gets lost and arrives with the wrong order. A very small pizza and a large tub of coleslaw are all you have.",
            "critical_failure": "The pizza arrives, and Dad, in his fury, throws it into the hedge. A fox gets the best barbecue of its life.",
            "checks": {"money": 1, "intelligence": 1},
            "conditions": {"money": {"min": 15}},
            "effects": {"money": "-S", "happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
        {
            "label": "Hide the matches",
            "description": "For safety. For everyone.",
            "critical_success": "You find the matches, the lighter and the firelighters and hide them in a biscuit tin. Dad finds the barbecue is already lit, by a miracle, and is happy.",
            "success": "You hide the matches with flair. Dad, unaware, spends ten minutes searching and cooks on a much calmer flame.",
            "mild_success": "You hide some of the matches and Dad finds the others. The patio is saved, mostly.",
            "mild_failure": "Dad finds the biscuit tin straight away and stares at you over the barbecue, spatula raised.",
            "failure": "You hide the matches so well that nobody can light anything. The coals sit, cold, and the burgers sit with them.",
            "critical_failure": "You hide the matches in the apron pocket, and Dad finds them with the tongs and then a small fire. The apron is slightly singed.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Bring out your own buns",
            "description": "A master baker does not serve a burger on shop bread.",
            "critical_success": "Dad takes one bite of the bun, removes the medal from his apron and pins it on you. The family cheers.",
            "success": "The buns are a triumph. Dad says the burgers have never tasted better and takes all the credit, happily.",
            "mild_success": "The buns are lovely and slightly too big for the burgers. People manage.",
            "mild_failure": "Dad toasts the buns. You watch them turn black without blinking.",
            "failure": "Dad takes it as a comment on his cooking and refuses to fill them.",
            "critical_failure": "A bun catches light and rolls under the shed. The shed takes an interest.",
            "conditions": {"experiences": ["master_baker"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
