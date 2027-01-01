# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   school_robot_rebellion [school/robot_rebellion.py]: build_a_robot on a win (in 3 days)
# --- End of story links ---

# The Science Fair

EVENT = {
    "id": "school_science_fair",
    "stages": ["teen"],
    "title": "The Science Fair",
    "description": (
        "The school science fair is on Friday. The prize is a trophy shaped "
        "like a beaker and a voucher for the garden centre.\n\n"
        "Last year's winner grew a potato that could whistle. The bar is "
        "high."
    ),
    "options": [
        {
            "label": "Build a volcano",
            "description": "Classic. But bigger. Much bigger.",
            "critical_success": "Your volcano erupts in perfect rainbow lava. The judges cry. A geologist from the university asks to buy it.",
            "success": "A glorious eruption. First prize and a garden centre voucher.",
            "mild_success": "It erupts, a bit. Mostly it fizzes politely. Third place.",
            "mild_failure": "It erupts all over the judges. You get a certificate for 'enthusiasm' and a dry-cleaning bill.",
            "failure": "The volcano becomes dormant, then very suddenly active. The sports hall is evacuated.",
            "critical_failure": "You added too much of everything. The volcano achieves a geological event. The school now has a crater.",
            "checks": {"intelligence": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"intelligence": "+M", "academics": "+M", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Out-erupted by their own science fair volcano",
            "money_gained": {"success": "+XS"},
        },
        {
            "label": "Build a robot",
            "description": "From a toaster, two hoovers and your dad's drill.",
            "critical_success": "The robot walks, talks and wins first prize, and everything you learned building it stays with you. It looks at you with real affection. It also looks at the door.",
            "success": "The robot wins a prize and calls you 'creator'. It seems very keen to see the world.",
            "mild_success": "The robot wobbles across the hall and comes fourth. On the bus home, it asks a lot of questions.",
            "mild_failure": "The robot hoovers up the judges' notes and then the judges' shoes.",
            "failure": "The robot refuses to perform and spends the fair sulking in a cupboard.",
            "critical_failure": "The robot takes your dad's drill and your dad's car. Neither is seen again.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "critical_success_effects": {"intelligence": 25},
            "effects": {"intelligence": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20},
            "followup": {"event": "school_robot_rebellion", "in_days": 3},
        },
        {
            "label": "Study whether plants like music",
            "description": "Play heavy metal to a cactus.",
            "critical_success": "The cactus starts headbanging. It's on the local news. The cactus gets an agent.",
            "success": "Clear results: the cactus loves heavy metal. Second prize.",
            "mild_success": "The cactus seems mildly interested. A respectable sixth.",
            "mild_failure": "The cactus wilts. You can't tell if it's the music or your singing.",
            "failure": "Your neighbours call the police about the noise. The cactus is taken in for questioning.",
            "critical_failure": "The cactus starts its own band and kicks you out of it.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "standing": {"failure": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "school_recorder_concert"}]},
                    "success": "Clear results: the cactus loves heavy metal and leans away from the recorder. Second prize.",
                    "mild_success": "You test one damp recorder on a fern. The fern's opinion is recorded as 'no'.",
                    "failure": "You play the cactus 'Frère Jacques' in a round. The neighbours call the police.",
                }
            ],
        },
        {
            "label": "Copy last year's whistling potato",
            "description": "Buy a potato. Teach it to whistle.",
            "critical_success": "Your potato whistles a symphony. The original potato's owner concedes and the potatoes start a duet.",
            "success": "It whistles! Badly, but it whistles. Second prize.",
            "mild_success": "It hums. That counts as something, says one generous judge.",
            "mild_failure": "It just sits there being a potato. The judges are not impressed.",
            "failure": "Your potato is disqualified for copying, and the original potato glares at you from its trophy.",
            "critical_failure": "The potato whistles one note so high every dog in town arrives at once.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "-XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
