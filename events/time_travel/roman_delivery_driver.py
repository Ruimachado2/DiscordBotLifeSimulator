# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_time_roman_delivery_driver [time_travel/after_time_roman_delivery_driver.py]: offer_him_tea_and_directions on a win (in 2 to 8 days)
#   after_time_roman_delivery_driver_badly [time_travel/after_time_roman_delivery_driver_badly.py]: offer_him_tea_and_directions on a loss (in 2 to 8 days)
# --- End of story links ---

# The Roman Delivery Driver

EVENT = {
    "id": "time_roman_delivery_driver",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Roman Delivery Driver",
    "description": (
        "There is a knock at the door. A man in a tunic and a laurel "
        "wreath stands on the step, holding a parcel and a clipboard made of "
        "a small wax tablet.\n\n"
        "He says he has a parcel for 'a Mr or Ms Whoever-Lives-Here, in "
        "about two thousand years'. He is very, very lost."
    ),
    "options": [
        {
            "label": "Sign for the parcel",
            "description": "It has your address on it. Roughly.",
            "critical_success": "Inside is a beautiful mosaic tile set that fits your kitchen perfectly. The driver beams, winks and gets a good tip in a coin you cannot place.",
            "success": "The parcel holds a handsome olive oil jar and a note saying 'enjoy'. It is delicious.",
            "mild_success": "It is a box of rather good figs, a little past their best. You eat them anyway.",
            "mild_failure": "The parcel contains four sandals and a small stone lion. Neither fits.",
            "failure": "The parcel is a very large and loud lyre. The neighbours knock on the wall by ten o'clock.",
            "critical_failure": "The parcel is a full set of Latin homework addressed to someone else and marked 'urgent'. You get the blame.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "+XS", "social": "+S"},
            "money_lost": {"critical_success": "-XS"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Offer him tea and directions",
            "description": "Everyone gets lost.",
            "critical_success": "The driver loves the tea, tells you three stories about chariots and goes away at last with a map you drew on a napkin. You feel like a diplomat.",
            "success": "A kind chat and a sensible set of directions send him off with a grateful bow.",
            "mild_success": "He drinks the tea all at once and leaves a bit less lost than before.",
            "mild_failure": "He cannot read your map as he does not know what a roundabout is. You both stare at it a long while.",
            "failure": "He spills the tea on his tunic and has to dry it by your radiator for an hour.",
            "critical_failure": "He decides you are the emperor and kneels in your hall. You have to talk him out of it for twenty minutes.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS", "happiness": "+S"},
        },
        {
            "label": "Say he has the wrong house",
            "description": "No parcels, no questions.",
            "critical_success": "He bows, thanks you for your honesty and tips his wreath. As he leaves, a gold coin rolls onto your doormat.",
            "success": "He nods and wanders off down the street, muttering at the house numbers. You close the door with a clear conscience.",
            "mild_success": "He leaves with a shrug and you go back to your day. It is quiet.",
            "mild_failure": "He looks so sad as he walks away that you feel a bit bad for ten minutes.",
            "failure": "He leaves the parcel on the step and a neighbour signs for it, then blames you.",
            "critical_failure": "He argues the point in Latin for an hour. It is, honestly, quite persuasive.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-XS", "happiness": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Ask him about Rome",
            "description": "A chance to find out about the old days.",
            "critical_success": "He tells you everything, from where the best bakery was to how the gossip worked. You have the most interesting evening in years.",
            "success": "A delightful chat about baths, bread and traffic. You learn more than a term of history gave you.",
            "mild_success": "He is a little vague, mostly about parking, but you enjoy it.",
            "mild_failure": "He only wants to talk about his delivery rota. It is a long rota.",
            "failure": "He gets homesick and starts to sniff. You hand him a tissue and wait.",
            "critical_failure": "He tells you the secret of a famous lost recipe and then insists you forget it. You cannot, and it nags you for weeks.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "+XS"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "time_victorian_lodger"}]},
                    "success": "He's delighted to talk. You've had practice with visitors from the past, and at least this one doesn't want kippers.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "time_victorian_lodger",
                                "option": "rent_him_the_spare_room",
                                "outcome": "win",
                            }
                        ]
                    },
                    "failure": "He gets homesick and sniffs. You hand him one of Sir Reginald's enormous handkerchiefs.",
                },
                {
                    "conditions": {"flags": ["mus_volunteer"]},
                    "success": "He corrects three of the museum's labels. The other volunteers will be very proud of you.",
                    "failure": "You mention you dust a model of a man just like him. He starts to sniff.",
                },
            ],
        },
    ],
}
