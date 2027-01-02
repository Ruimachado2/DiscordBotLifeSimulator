# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_infinite_meeting [work/after_work_infinite_meeting.py]: say_shall_we_take_this_offline on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Meeting That Never Ends

EVENT = {
    "id": "work_infinite_meeting",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Meeting That Never Ends",
    "description": (
        "The 'quick meeting' started at 9 a.m. It is now dark outside. Nobody has left. The agenda has grown a second page, then a third. A man called Derek has just said 'let's come back to that' for the forty-first time.\n\nThe clock on the wall appears to be going backwards."
    ),
    "options": [
        {
            "label": "Say 'let's finish this later'",
            "key": "say_shall_we_take_this_offline",
            "description": "The most powerful words in office magic.",
            "critical_success": "The words ring out like a church bell. Time restarts. Everyone goes home, and you're thanked in a company-wide email.",
            "success": "There's a stunned silence, then chairs scrape and everyone flees. You're home in time for tea.",
            "mild_success": "Half the room leaves. The other half start a new meeting about whether to finish this one later. You escape through the window.",
            "mild_failure": "Derek happily agrees and books another meeting about finishing this one later. It's tomorrow. All day.",
            "failure": "Nobody hears you. You say it louder. Derek says 'great point, let's save that for later' and writes it on a flip chart.",
            "critical_failure": "Saying it was against the rules. You are made Chair. The meeting is now your responsibility, forever.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
        {
            "label": "Pretend to have a dentist appointment",
            "conduct": "shifty",
            "description": "A classic for a reason.",
            "critical_success": "Your excuse is so convincing that everyone wishes you luck and someone sends flowers. You go to the pub instead.",
            "success": "You slip out with a pained expression. Nobody questions it. Freedom smells like the car park.",
            "mild_success": "You escape, but a colleague offers to drive you to the dentist. You end up having a check-up. Two fillings.",
            "mild_failure": "Your manager is also going to that dentist, at that time. You both sit in the waiting room, silently.",
            "failure": "Derek is a qualified dentist. He inspects your teeth right there on the conference table. The meeting continues around you.",
            "critical_failure": "You lie so well you start to believe it. You turn up at a dentist, get a tooth out and return to find the meeting still going.",
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S", "mild_success": "-S"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Embrace the meeting",
            "description": "Get comfy. Grow old here.",
            "critical_success": "You reach meeting wisdom. You understand the agenda. You see Derek's true form. You're promoted to Head of Meetings.",
            "success": "You become one with the meeting. You build a small fort out of handouts and are oddly happy. Your manager calls it 'engagement'.",
            "mild_success": "You doze off and wake at 4 a.m. The meeting has ended. Someone has left you a biscuit and a job to do.",
            "mild_failure": "Days pass. You grow a short beard, or the beginnings of one. Derek circles back again.",
            "failure": "You miss a birthday, a bin day and a whole series of your favourite programme. The meeting notes say you 'contributed nothing'.",
            "critical_failure": "You are written into the agenda as a permanent item. Item 7: 'You'. Every meeting now discusses you for an hour.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-XS", "job_performance": "+S"},
            "critical_success_sets": {"income": "+2"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "work_floor_thirteen", "option": "press_the_button"}]
                    },
                    "success": "You know this quiet beige feeling from Floor 13, and you feel right at home. Your manager is amazed.",
                    "mild_success": "Someone passes round posh biscuits you've only seen upstairs. You ask nothing.",
                    "failure": "The meeting notes are being written by someone in a Floor 13 lanyard. There may be no end to this.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_boss_the_new_mug",
                                "option": "use_it_proudly",
                                "outcome": "win",
                                "within_days": 30,
                            }
                        ],
                    },
                    "success": "You settle in with the mug that has your name on, spelled nearly right, and drink your way through every item. Somebody calls it 'engagement'.",
                    "failure": "You settle in with your new mug and miss a birthday, a bin day and a series of your favourite programme. The meeting notes mention 'slurping'.",
                },
            ],
        },
        {
            "label": "Break the clock",
            "description": "If time is the problem, fix time.",
            "critical_success": "You smash the clock and the whole meeting ends instantly, along with every other meeting in the building. You are a legend in the staff room.",
            "success": "The clock shatters and time snaps back to normal. It's 9:15. Everyone leaves, confused but grateful.",
            "mild_success": "The clock stops. So does the meeting, though nobody's sure why. You get a written warning for damage to property.",
            "mild_failure": "You throw a stapler at the clock and hit Derek. He circles back, angrily.",
            "failure": "The clock is bolted on with industrial screws. You dangle from it for an hour while the meeting carries on beneath you.",
            "critical_failure": "Breaking the clock sends the meeting back to 9 a.m. Monday. Everyone has to start again. Derek is thrilled.",
            "performance_lost": {"mild_success": "-S"},
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-L"},
            "failure_effects": {"stress": 20, "money": "-S"},
        },
    ],
}
