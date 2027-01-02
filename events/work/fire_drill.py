# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_fire_drill [work/after_work_fire_drill.py]: rescue_the_office_plant on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Fire Drill

EVENT = {
    "id": "work_fire_drill",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Fire Drill",
    "description": (
        "The alarm goes off for the monthly fire drill. Gary from Facilities, in a hi-vis "
        "vest two sizes too small, is timing everyone with a stopwatch and a whistle he "
        "blows constantly.\n\n"
        "Gary has announced that the slowest department will 'face consequences'."
    ),
    "options": [
        {
            "label": "Follow the rules exactly",
            "description": "Walk, don't run. Leave your bag. Assemble.",
            "critical_success": "You are the first out, perfectly calm, bag-free. Gary gives you his whistle. It is the greatest honour Facilities can give.",
            "success": "You reach the assembly point in record time. Gary nods at you. A rare and precious nod.",
            "mild_success": "You get out in good time, but stand at the wrong assembly point with a group from the dentist next door.",
            "mild_failure": "You walk so carefully that a pensioner with a walking frame overtakes you on the stairs.",
            "failure": "You follow the signs exactly, but someone has put them up backwards. You end up on the roof.",
            "critical_failure": "You obey the rules so closely that you refuse to leave until a real fire officer gives the order. Gary has you carried out.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "social": "+S"},
        },
        {
            "label": "Rescue the office plant",
            "conduct": "kind",
            "description": "Nobody gets left behind. Not even Fernando.",
            "critical_success": "You carry Fernando the fern out like a hero in a disaster film. The local paper runs a photo. Fernando looks wonderful.",
            "success": "You come out of the building, which has no smoke at all, holding the fern. Your colleagues cheer. Gary adds thirty seconds to your time.",
            "mild_success": "You save the fern, but drop half its soil on the stairs. Facilities send you a bill for hoovering.",
            "mild_failure": "You grab the wrong plant. It's plastic. Everyone saw.",
            "failure": "The fern is heavier than it looks. You get stuck in the revolving door with it for ten minutes. Your department comes last.",
            "critical_failure": "The plant is a cactus. You carry it hugged to your chest for four flights. Your department comes last and you come out spiky.",
            "checks": {"health": 1, "happiness": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": -15},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "work_plant_promoted", "option": "congratulate_your_new_boss"}
                        ]
                    },
                    "success": "You carry out the yucca, who is more senior than you. It's the best career move you've made. Gary still adds thirty seconds to your time.",
                    "mild_success": "The yucca gives no thanks. Management will hear about this, or possibly not.",
                    "failure": "The yucca is heavier since its promotion. You're both stuck in the revolving door for ten minutes.",
                }
            ],
        },
        {
            "label": "Stay at your desk and keep working",
            "description": "It's only a drill. You have emails.",
            "critical_success": "You clear your entire inbox in the silence. Your manager is stunned by your output and doesn't ask how.",
            "success": "You get a full hour of peace and finish a week's work. Nobody notices you never left.",
            "mild_success": "You get some work done before Gary finds you, blows his whistle in your ear and marks you down as 'deceased'.",
            "mild_failure": "Gary finds you instantly and makes you do the drill again, alone, while he times you.",
            "failure": "The building is locked behind everyone. You spend the night in the office with the vending machine, which is not good company.",
            "critical_failure": "You're named in the safety report as 'the reason we can't have nice things'. It's read out to all new staff for years.",
            "performance_lost": {"critical_failure": "-S"},
            "checks": {"stress": -1},
            "effects": {"money": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Climb down the outside",
            "key": "abseil_down_the_outside",
            "description": "Lanyards tied together. Fastest route.",
            "critical_success": "You glide down the building like a secret agent and land at the meeting point before the alarm finishes. Gary is so impressed that he resigns.",
            "success": "You bounce down five floors on a rope of lanyards and land in a hedge. Your department wins by a mile.",
            "mild_success": "The lanyards hold until the first floor. You drop the last bit into the smokers' shelter. Your department still wins.",
            "mild_failure": "The lanyards stretch. You end up dangling outside the CEO's window during his video call with investors.",
            "failure": "The knot gives way on the third floor. You land in the skip by the car park, which is mostly full of old swivel chairs.",
            "critical_failure": "Every lanyard snaps at once. Gary blows his whistle all the way down.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Climbed down from a fire drill on a rope made of name badge straps",
        },
    ],
}
