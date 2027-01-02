# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_christmas_lights [neighbours/after_neighbour_christmas_lights.py]: join_in_with_your_own_display on a loss (in 2 to 8 days)
#   after_neighbour_christmas_lights_well [neighbours/after_neighbour_christmas_lights_well.py]: join_in_with_your_own_display on a win (in 2 to 8 days)
# --- End of story links ---

# The Lights Next Door

EVENT = {
    "id": "neighbour_christmas_lights",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Lights Next Door",
    "description": (
        "Your neighbour's Christmas lights went up in October. Nobody can now say which October. They are bright enough to read by. "
        "A plastic reindeer on the roof nods slowly in the wind, and its nose is a lighthouse.\n\n"
        "Your bedroom is now a pleasant shade of red at three in the morning."
    ),
    "options": [
        {
            "label": "Ask them to turn them off at night",
            "description": "A polite word over the fence.",
            "critical_success": "They turn the lights off at ten each night, and leave a Christmas card and a bottle of sherry on your step.",
            "success": "They agree at once and apologise. The lights go off at ten and your room goes back to being dark.",
            "mild_success": "They agree to turn off most of them. The reindeer remains, glowing quietly in the dark.",
            "mild_failure": "They agree to a timer, but set it for the wrong time. The lights go off at noon.",
            "failure": "They say it is for charity and gesture at a very small tin. You put a pound in it and the lights stay on.",
            "critical_failure": "They are offended and add more lights. The reindeer gets a friend, and the friend is bigger.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS"},
            "money_lost": {"failure": -1},
        },
        {
            "label": "Buy very thick curtains",
            "key": "buy_blackout_curtains",
            "description": "You can buy darkness.",
            "critical_success": "The curtains are perfect. You sleep for ten hours in a cave of velvet and wake up feeling like a new person.",
            "success": "The curtains do the job. Your room is as dark as the bottom of a well, and you are delighted.",
            "mild_success": "The curtains block most of the light. A thin red line at the edge reminds you of the reindeer.",
            "mild_failure": "The curtains arrive in the wrong size. You hang them anyway and they look like a short pair of trousers.",
            "failure": "The curtains block the light but also the window. In the morning you cannot tell whether it is day or night.",
            "critical_failure": "The curtain rail falls off the wall in the night and you wake up under a heavy velvet blanket, in a red glow.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-S", "stress": "-M", "health": "+XS"},
        },
        {
            "label": "Join in with your own display",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_perpetual_motion",
                                "option": "switch_it_on_properly",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "mild_success": "Your display gets its power from the machine in the shed, so it never goes off. Everyone is losing patience.",
                    "success": "Your display runs off the perpetual motion machine. It outshines the reindeer and costs nothing. The road queues up.",
                    "failure": "The machine sends out too much power and every light bulb on the street bursts. Everyone looks at your shed.",
                },
            ],
            "description": "If you cannot beat them, light up.",
            "critical_success": "Your lights are tasteful, warm and well-timed. The street votes it Best Display and your neighbour, grudgingly, gives you a trophy of tinsel.",
            "success": "Your display is small but cheerful. The two of you have a friendly rivalry that makes the whole road smile.",
            "mild_success": "Your lights twinkle and flash a bit. Some passers-by are charmed and one is a bit dizzy.",
            "mild_failure": "Half your lights do not work and you are not sure which half. The display looks like a secret code.",
            "failure": "You blow a fuse and the whole street goes dark for a minute. Everyone looks at you.",
            "critical_failure": "You plug the last string into the first. You light up brighter than the reindeer, and then the whole street goes dark, and so, for good, do you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "-S", "happiness": "+M", "social": "+S"},
            "deadly": "Lit up like a reindeer on a ladder in front of the whole street",
        },
        {
            "label": "Enjoy the show",
            "description": "It's quite pretty, really.",
            "critical_success": "You sit by the window with a cup of cocoa and watch the lights twinkle. It is the most peaceful hour of your year.",
            "success": "You watch the reindeer nod and it does you good. A small, odd, warm feeling settles on you.",
            "mild_success": "It is bright, but you get used to it. You wear an eye mask and call it festive.",
            "mild_failure": "The lights flash in time with some music you cannot hear. You find yourself tapping along against your will.",
            "failure": "The glare gives you a headache, and you end up with a sore forehead and a grumpy mood.",
            "critical_failure": "You stare at the lights for so long that you see them every time you blink. The reindeer follows you into your dreams.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
    ],
}
