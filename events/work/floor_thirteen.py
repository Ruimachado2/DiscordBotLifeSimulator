# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   work_floor_thirteen_do [work/floor_thirteen_do.py]: press_the_button on a win (in 10 to 30 days), if its conditions hold
# --- End of story links ---

# The Lanyard for Floor 13

EVENT = {
    "id": "work_floor_thirteen",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Lanyard for Floor 13",
    "description": (
        "You find a lanyard in the lift. The pass says 'FLOOR 13 – ALL ACCESS'. Your "
        "office building has twelve floors. When you hold the pass to the lift panel, "
        "a thirteenth button slides out of the wall and glows a soft beige.\n\n"
        "Somewhere upstairs, a kettle is boiling."
    ),
    "options": [
        {
            "label": "Press the button",
            "description": "Curiosity never hurt anyone in an office.",
            "critical_success": "Floor 13 is the secret executive lounge: free cake, massage chairs and a pay rise for anyone who finds it. You found it.",
            "success": "Floor 13 is a quiet office where everyone is very kind and the biscuits are posh. They give you a raise for visiting.",
            "mild_success": "Floor 13 is just a storeroom full of old staplers, but there's a lovely view, a free cup of tea and a payroll mistake that gives you a raise.",
            "mild_failure": "Floor 13 is the 1987 office party, still going. You get stuck doing the conga for three hours.",
            "failure": "Floor 13 is the department where lost emails go. They make you sort them. You're there until midnight.",
            "critical_failure": "Floor 13 is HR's secret floor. They have files on everyone. Including a very long one about you.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "sets": {"income": "+2"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Hand it in at reception",
            "conduct": "honest",
            "description": "It's not yours. Do the right thing.",
            "critical_success": "Reception thanks you and gives you a reward: a lifetime pass to the staff canteen's secret menu.",
            "success": "Reception gives you a gold star sticker and a slightly unnerving wink.",
            "mild_success": "Reception takes the lanyard and says 'we've been waiting for you'. You choose not to ask.",
            "mild_failure": "Reception says there's no such floor and hands you the lanyard back. It's warm.",
            "failure": "The lanyard keeps turning up in your pocket, your desk drawer and your lunch. It wants you to use it.",
            "critical_failure": "Reception has never heard of you. You said good morning to them an hour ago. Your pass no longer works anywhere but floor 13.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Take the stairs instead",
            "description": "Lifts can't be trusted. Stairs can.",
            "critical_success": "Between floors 12 and 14 you find a hidden door. Behind it: a gym, a sauna and a pool nobody else uses.",
            "success": "You count the stairs carefully and find floor 13 is just a cupboard. It has a comfy chair. It's your secret nap room now.",
            "mild_success": "You find nothing but get a good workout. Your legs hurt in a satisfying way.",
            "mild_failure": "The stairs keep going. And going. You emerge on the roof forty minutes later, sweaty and confused.",
            "failure": "The stairs loop back to the ground floor every time. You spend your lunch break walking in a circle.",
            "critical_failure_effects": {"stress": 30},
            "critical_failure": "You walk the stairs all afternoon and come out in a different building, in a different town, next to a goat.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "health": "+S"},
        },
    ],
}
