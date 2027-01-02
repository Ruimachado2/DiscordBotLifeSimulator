# The Matching Costume

EVENT = {
    "id": "season_spooky_matching_costume",
    "season": "spooky",
    "weight": 2,
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Matching Costume",
    "description": (
        "You walk into the Halloween party dressed as a very well-made skeleton chef. So does a stranger by the dip.\n\n"
        "You have the same hat. You have the same ladle. Neither of you has blinked in a full minute."
    ),
    "options": [
        {
            "label": "Do a double act",
            "description": "If you can't beat them, join them.",
            "critical_success": "You and the other skeleton chef invent a whole cooking show on the spot. The room is silent, then roars. You win the costume prize jointly and an offer of a podcast.",
            "success": "You bicker over an imaginary soup and the crowd loves it. People ask where you rehearsed.",
            "mild_success": "A few chuckles. You trade ladle jokes for ten minutes until the other chef wanders off to the buffet.",
            "mild_failure": "Your double act gets a polite smile and one confused cough. The other chef is much better at it.",
            "failure": "The stranger takes over the act and you end up as the apprentice. Everyone takes photos of them.",
            "critical_failure": "You both drop the ladle at the same time and the soup bowl on the table goes with it. You are asked to leave the buffet.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "You juggle three ladles-worth of imaginary dumplings for real. The other chef can only applaud.",
                    "failure": "Your juggling draws the crowd, and then the dip goes up in the air. The other chef takes the bow.",
                }
            ],
        },
        {
            "label": "Go and change",
            "description": "Somewhere there is a bin bag.",
            "critical_success": "You make a bin bag and a lamp into a magnificent haunted lampshade. People gasp. You are best in show.",
            "success": "You return as a ghost made of kitchen roll and it is surprisingly good. The skeleton chef looks jealous.",
            "mild_success": "The ghost costume is a bit see-through but nobody minds. You are a sheet who feels a bit silly.",
            "mild_failure": "Half the kitchen roll falls off in the hallway. You are a ghost who is slowly un-wrapping.",
            "failure": "The bin bag is not as spooky as you thought and the only thing it scares is the dog.",
            "critical_failure": "You get stuck in the kitchen roll and need two people and a scissor to free you. The photos are everywhere.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "+S"},
        },
        {
            "label": "Claim yours is the original",
            "description": "Point out the other one's cheap ladle.",
            "critical_success": "You are so convincing the other chef apologises, hands over their hat and goes home. You wear both hats.",
            "success": "You point out three details that prove yours came first. Nobody checks. The other chef sulks into the crisps.",
            "mild_success": "You win the argument, but it is a small argument and nobody is watching.",
            "mild_failure": "The other chef points out that their ladle has a built-in thermometer. This is hard to top.",
            "failure": "A crowd gathers to watch two skeletons argue about soup. You are the one who sounds like a fussy person.",
            "critical_failure": "It turns out the other chef made your costume and has the receipt. The crowd claps, for them.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Hide by the dip",
            "description": "Become part of the furniture.",
            "critical_success": "Nobody notices you for an hour and in that time you eat most of the dip. It is the calmest party of your life.",
            "success": "You find a comfy chair next to a plant and eat crisps. The plant is good company.",
            "mild_success": "You eat a lot of crisps and chat with a plant. You will leave early, happy.",
            "mild_failure": "The dip is gone by the time you arrive, and the other chef is standing where it was.",
            "failure": "You sit very still for so long somebody asks if you are part of the decorations.",
            "critical_failure": "You stand next to the real decorations for an hour. Someone pins a spider on your hat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} joins you behind the plant with crisps. Best party you've ever had.",
                    "failure": "{partner} has been chatting to the other skeleton chef for an hour, thinking it's you.",
                }
            ],
        },
        {
            "label": "Go and get her ladyship's old cape",
            "key": "member_fetch_the_good_cape",
            "description": "Three hundred years old. Nobody has that in a shop.",
            "conditions": {"flags": ["member_vampires"]},
            "critical_success": "You sweep back in and the room falls silent. The skeleton chef bows and hands you the prize voucher.",
            "success": "Real velvet, real moth holes, really scary. Yours is the only costume anybody talks about.",
            "mild_success": "It's splendid, though it smells strongly of the old box it was kept in.",
            "mild_failure": "It's so long that you spend the night being stood on.",
            "failure": "Somebody spills punch down it. The cleaning bill is yours.",
            "critical_failure": "The cape turns out not to like parties, and marches you home.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S"},
        },
    ],
}
