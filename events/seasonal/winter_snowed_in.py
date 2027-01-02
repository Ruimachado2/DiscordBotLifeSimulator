# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   season_snow_war_truce [seasonal/snow_war_rematch.py]: start_a_street_snow_war (in 2 to 5 days)
# --- End of story links ---

# Snowed In

EVENT = {
    "id": "season_winter_snowed_in",
    "faction": "neighbours",
    "season": "winter",
    "weight": 2,
    "title": "Snowed In",
    "description": (
        "You open the front door and find a wall of snow exactly the shape "
        "of your front door. Overnight the winter has buried the street, "
        "the cars and, possibly, the postman.\n\n"
        "The radio says nobody is going anywhere today. The snow agrees."
    ),
    "options": [
        {
            "label": "Dig your way out",
            "description": "One shovel against the whole of winter.",
            "critical_success": "You tunnel out like a heroic mole and keep going, clearing the whole street. The neighbours carry you shoulder-high to the corner shop, which gives you free soup.",
            "success": "You dig a proud, straight path to the road. Your arms are on fire, your cheeks are pink and you feel like a polar explorer.",
            "mild_success": "You clear half a path before your back starts to hurt. It's a path to nowhere, but it is a very tidy nowhere.",
            "mild_failure": "Every time you clear a bit, a snowplough drives past and fills it in again. You and the plough are now enemies.",
            "failure": "You dig with great energy straight into the neighbour's hedge. Your back clicks in a way that sounds expensive.",
            "deadly": "Built a very fine snow tunnel and stayed to admire it",
            "critical_failure": "You dig a magnificent tunnel, crawl in to admire it and the roof collapses. You're found in the thaw, still looking pleased with the arch.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "season_snow_war_truce",
                                "option": "launch_a_surprise_attack",
                                "outcome": "win",
                            }
                        ]
                    },
                    "mild_success": "You clear half a path while number twelve watch you very closely, remembering the ambush.",
                    "failure": "Number twelve remember your ambush. They fill the path in behind you and your back clicks turning round.",
                },
                {
                    "conditions": {"flags": ["item_car"]},
                    "success": "You dig a proud path, find the car and pat its frozen roof. It isn't going anywhere either.",
                    "failure": "You dig with great energy, find your own wing mirror with the shovel and then your back clicks.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "allot_waiting_list",
                                "option": "dig_the_whole_lot_over",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After Plot 14, snow is nothing. You dig a path as straight as a row of leeks.",
                    "failure": "You dig as you dug Plot 14, straight into the neighbour's hedge. Your back remembers both.",
                },
            ],
            "checks": {"health": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Hibernate properly",
            "description": "Blanket. Soup. Do not open the door until March.",
            "critical_success": "You build the ultimate blanket fort, find a forgotten tin of biscuits and sleep fourteen glorious hours. You emerge a new, very rested person.",
            "success": "A day of soup, slippers and old films. The snow can do what it likes; you are happily wrapped up like a sausage roll.",
            "mild_success": "You nap beautifully, but the heating keeps clicking off at the cosiest moment. Half bliss, half shivering.",
            "mild_failure": "By lunchtime you're going a bit mad from staying in. You have reorganised the spoons twice and started talking to the kettle.",
            "failure": "The power cuts out at noon. You spend the day under every blanket you own, eating cold beans by candlelight.",
            "critical_failure": "By evening you have read the back of every packet in the house, named the radiator and challenged your own reflection to chess. You lost.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Start a street snow war",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "season_snow_war_truce",
                                "option": "broker_the_truce",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The old truce holds just long enough for everyone to build forts. The whole street joins in. Glorious.",
                    "failure": "'You were the peacemaker!' cry the kids from number twelve, and show a traitor no mercy.",
                },
            ],
            "description": "If nobody can leave, everyone can play.",
            "critical_success": "Your snowball fight becomes a full street war with forts, flags and a peace treaty signed in hot chocolate. You are declared Snow General for life.",
            "success": "The whole street joins in. You meet neighbours you've ignored for years, and they all have terrible throwing arms. Glorious.",
            "mild_success": "A few neighbours join in, mostly kids who aim exclusively at your face. Still, you're laughing.",
            "mild_failure": "Your first snowball hits a car with a very sensitive alarm. The owner is not a fan of snow wars.",
            "failure": "The kids from number twelve form an alliance against you. You retreat indoors, soaked, outnumbered and slightly bruised.",
            "critical_failure": "You lob a snowball onto a roof and trigger a small avalanche that buries you, your shoe and your dignity. The neighbours film it. Lots of people watch the video.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "health": "-XS"},
        },
        {
            "label": "Order a delivery anyway",
            "description": "Somebody, somewhere, owns a snowmobile.",
            "critical_success": "A courier arrives on skis, wearing goggles, with your pizza still hot. They refuse a tip, salute and vanish into the blizzard. A legend.",
            "success": "Against all odds, your food arrives. The driver looks like they've crossed the Arctic. You give a very big tip and eat like royalty.",
            "mild_success": "Your food arrives three hours late and slightly frozen. You warm it on the radiator and call it a win.",
            "mild_failure": "The app says your food was 'handed to resident'. You've paid, and somewhere a snowman is eating your noodles.",
            "failure": "The driver gets stuck at the end of your road. You wade out to collect it and come back with half a pizza and one wet sock.",
            "critical_failure": "Your delivery is left at the wrong house, which is now under three metres of snow. You'll see that curry again in spring.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "happiness": "+M"},
        },
        {
            "label": "Melt a path with the forever-warm pebble",
            "description": "Glorp's gift is always warm. Snow is, after all, just cold water.",
            "conditions": {"flags": ["forever_warm_pebble"]},
            "difficulty": "easy",
            "critical_success": "The pebble melts a perfect path from your door to the road, and, with a tiny hiss, a heart shape for the postman. The whole street asks for a go.",
            "success": "You hold the pebble to the snow and it melts, one neat, steaming trail at a time. You're out in ten minutes, and nobody else is.",
            "mild_success": "The pebble melts a path, though it's a bit wiggly. It's enough to get out, and you feel very clever.",
            "mild_failure": "The pebble melts the snow, and then the puddle, which freezes again on the step. It's a start, and a slide.",
            "failure": "The pebble melts a path straight to a very surprised neighbour's door. They've got questions.",
            "critical_failure": "The pebble rolls out of your hand and down a drain. It's warm down there, and you can hear it humming.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send word to Sallow House",
            "key": "member_send_word_to_sallow_house",
            "description": "Snow means nothing to people who can fly.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "A sleigh arrives at midnight with a hamper, a fur rug and her ladyship, who digs out the whole street for fun.",
            "success": "Bats drop soup, bread and a hot water bottle at your window. You're very well looked after.",
            "mild_success": "A single bat brings a single crumpet. It's a good crumpet.",
            "mild_failure": "They reply that they'd love to help, once it's dark, in spring.",
            "failure": "The household asks if you could come round to them instead, as they're out of milk.",
            "critical_failure": "Mr Hobday sets off to rescue you and needs rescuing. You dig until you ache.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
    ],
}
