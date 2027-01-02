# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_wifi_names [neighbours/after_neighbour_wifi_names.py]: knock_and_say_hello on a loss (in 2 to 8 days)
#   after_neighbour_wifi_names_well [neighbours/after_neighbour_wifi_names_well.py]: knock_and_say_hello on a win (in 2 to 8 days)
# --- End of story links ---

# The Wi-Fi Name War

EVENT = {
    "id": "neighbour_wifi_names",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Wi-Fi Name War",
    "description": (
        "The neighbours have renamed their Wi-Fi 'WE CAN HEAR YOUR "
        "BLENDER'. Yesterday it was 'STOP SINGING IN THE SHOWER'. This "
        "morning it's 'WHO EATS SOUP AT 3AM'.\n\n"
        "You do eat soup at 3am. Your router blinks at you, ready for war."
    ),
    "options": [
        {
            "label": "Rename yours back",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "war_first_strike", "option": "stand_with_the_aliens"}
                        ]
                    },
                    "mild_success": "'GRZLX SAYS HELLO' goes down badly, since they remember whose side you took.",
                    "success": "'REMEMBER THE RAY?' settles it. Their Wi-Fi becomes 'fair enough' overnight.",
                    "failure": "Their new name is 'ASK THEM WHOSE SIDE THEY WERE ON', and you have to lie down.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_cat_translator",
                                "option": "listen_to_his_gossip",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Armed with Lord Whiskerton's gossip, you pick 'WE KNOW ABOUT THE MILK'. Their router goes silent for a week.",
                    "critical_success": "'WE KNOW ABOUT THE MILK' is so devastating that they bring round a crate of it.",
                },
            ],
            "description": "'YOUR CAT HATES YOU' should do it.",
            "critical_success": "Your Wi-Fi names are so funny that the whole street follows the fight like a TV show. The neighbours give up and bring a fruitcake.",
            "success": "'YOUR CAT HATES YOU' works perfectly. The next morning their Wi-Fi just says 'fair'.",
            "mild_success": "They reply with 'OK BLENDER FAN'. A draw, but a good one.",
            "mild_failure": "You make a spelling mistake. Their next one is just 'SPELLING'. It stings.",
            "failure": "They hit back with something about your haircut so accurate that you have to lie down.",
            "critical_failure": "You accidentally name your Wi-Fi after your own password. Next door now streams films on your bill.",
            "checks": {"intelligence": 1, "happiness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Knock and say hello",
            "description": "Maybe there's a real person behind the router.",
            "critical_success": "It's a lonely old couple who were just trying to get your attention. You now have soup with them at 3am, together.",
            "success": "They're lovely and a bit embarrassed. Their Wi-Fi becomes 'SORRY ABOUT THE SOUP THING'.",
            "mild_success": "They're polite but awkward. The Wi-Fi names stop, mostly.",
            "mild_failure": "Nobody answers, but the Wi-Fi changes to 'WE SAW YOU KNOCK'.",
            "failure": "They answer the door wearing headphones and say 'WHAT?' at you for ten minutes.",
            "critical_failure": "You knock at the wrong house. It's the police station. They're very interested in the soup.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Break into their Wi-Fi",
            "key": "hack_their_router",
            "description": "You watched a video once.",
            "critical_success": "You get in and rename their Wi-Fi 'I LOVE MY NEIGHBOURS'. They cry, and bake you a cake.",
            "success": "You get into their Wi-Fi box and set their internet to only show videos of ducks. The fight is over.",
            "mild_success": "You change their Wi-Fi to 'BLENDER IS FINE ACTUALLY'. Small but sweet.",
            "mild_failure": "You turn your own internet off and can't work out how to get it back.",
            "failure": "Your laptop starts smoking. The neighbours' next Wi-Fi name is 'WE CAN SMELL THAT'.",
            "critical_failure": "You break into the whole street's internet by mistake. The internet company sends you a very large bill.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "failure_effects": {"money": "-M"},
        },
        {
            "label": "Stop eating soup at 3am",
            "description": "They've got a point.",
            "critical_success": "You start sleeping properly. You feel like a new person, and the neighbours name their Wi-Fi 'PROUD OF YOU'.",
            "success": "Early nights suit you. You feel fresher and the Wi-Fi names turn kinder.",
            "mild_success": "You switch to soup at 2am. It's a compromise.",
            "mild_failure": "You lie awake at 3am thinking about soup. It's worse.",
            "failure": "You give in at 4am and eat three bowls. Their Wi-Fi now says 'BACK ON THE SOUP'.",
            "critical_failure": "You sleepwalk next door and eat their soup. They have photos.",
            "checks": {"stress": -1, "health": 1},
            "effects": {"health": "+M", "stress": "-M"},
        },
    ],
}
