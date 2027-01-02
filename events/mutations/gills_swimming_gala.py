# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mutation_gills_swimming_gala [mutations/after_mutation_gills_swimming_gala.py]: run_a_breathe_like_a_fish_class_instead on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Only for a character with gills.

EVENT = {
    "id": "mutation_gills_swimming_gala",
    "title": "The Swimming Gala",
    "description": (
        "The leisure centre is holding a charity swimming show, and somebody has signed you up. Your name is on the poster. Next to it, in brackets, someone has written '(the one with gills)'.\n\nThe other swimmers have started saying quietly that it's not fair."
    ),
    "conditions": {"flags": ["mut_gills"]},
    "weight": 3,
    "options": [
        {
            "label": "Swim the whole thing underwater",
            "description": "Why come up? There's nothing up there for you.",
            "critical_success": "You glide the full length without surfacing once, then do another forty for charity. The crowd chants your name. A small child asks if you're a mermaid, and you say yes.",
            "success": "You win by half a length and raise a lovely sum for the donkey sanctuary. Nobody can prove you cheated, because breathing isn't against the rules.",
            "mild_success": "You win, but the judges argue about it for an hour. Your medal has a little star on it that means 'not sure this counts'.",
            "mild_failure": "You get so comfortable down there that you forget it's a race. You're found an hour later, chatting to the drain.",
            "failure": "You're disqualified for 'not being entirely human'. The lifeguard reads the rule out twice, very slowly.",
            "critical_failure": "The chlorine gets in your gills. You spend the afternoon coughing bubbles in the car park while someone else's nan wins your race.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S", "social": "-S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mutation_canal_dare",
                                "option": "swim_across",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the old canal, the leisure centre is like swimming in lemonade. You win by half a length.",
                    "failure": "The video from the old canal is shown to the judges. You're disqualified for 'previous gills'.",
                },
            ],
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["was_frog"]},
                    "success": "You did a long stretch as a frog, so splashing like a person takes real acting. You come a convincing third.",
                    "failure": "Halfway down the lane your legs remember the pond. The frog kick gives you away, and a lifeguard 'rescues' you.",
                }
            ],
            "label": "Swim like a normal person",
            "description": "Come up for air. Pretend it's hard.",
            "critical_success": "Your fake gasping is so convincing that you win Best Effort as well as the race. Nobody suspects a thing.",
            "success": "You splash about, gasp dramatically and come a respectable third. The other swimmers stop muttering.",
            "mild_success": "You come up for air at the right moments, mostly. One lap you forget, and people notice, but they're polite about it.",
            "mild_failure": "Your gills flap every time you come up, like little curtains. People complain more loudly.",
            "failure": "You overdo the gasping and a lifeguard 'rescues' you. You are carried out of the pool, perfectly fine and very embarrassed.",
            "critical_failure": "You hold your breath out of habit, forget to use your gills and forget to use anything else. You faint in the shallow end and nobody likes to disturb you. Too late, somebody does.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "deadly": "Forgot which way of breathing was on",
        },
        {
            "label": "Run a 'breathe like a fish' class instead",
            "description": "Use your gift to make money. Charge a fiver.",
            "critical_success": "The class sells out, then the next one does too. The leisure centre gives you a class every Tuesday and a staff badge. You have never been prouder of a badge.",
            "success": "Nobody learns to breathe underwater, but everyone has a lovely time and pays up. You pocket the fivers with a clear conscience.",
            "mild_success": "Three people turn up. One of them is your mum. Still, it's fifteen pounds.",
            "mild_failure": "Everyone holds their breath for as long as they can and then sues you, gently, for a refund.",
            "failure": "The leisure centre says you need a qualification in fish. You don't have one. You spend the afternoon refunding people.",
            "critical_failure": "A man in your class insists he has grown gills too. He hasn't. He's very upset, and so is his solicitor.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Pull out and sit in the steam room",
            "description": "Your gills love a steam room. So do you.",
            "critical_success": "The steam room is heaven. Your gills open like flowers, your worries disappear and a retired vicar teaches you a very good joke.",
            "success": "You sit in the steam while everyone else races. Your gills are happier than they've been in weeks.",
            "mild_success": "It's lovely, but someone keeps throwing scented oil on the hot stones. Your gills make a small whistling noise.",
            "mild_failure": "The steam room is closed for cleaning. You sit in the sauna instead, and your gills dry out like crisps.",
            "failure": "Everyone at the gala calls you a coward. It's on the leisure centre's Facebook page by teatime.",
            "critical_failure": "You fall asleep in the steam and wake up looking like a boiled prawn. The gala is over. Your name is still on the poster.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
