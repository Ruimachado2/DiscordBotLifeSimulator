# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_boss_the_new_mug [cast/boss_the_new_mug.py]: have_it_out_with_them on a big win (in 2 to 7 days), if its conditions hold
# --- End of story links ---

# A boss with a grudge has found you a special job.

EVENT = {
    "id": "cast_boss_grudge",
    "title": "A Special Little Job",
    "conditions": {"flags": ["has_job"], "cast": {"boss": {"max": -2}}},
    "weight": 2,
    "description": "{boss} is smiling, which is new. 'I've got a special little job for you,' they say. 'Nobody else would do.' Behind them is a box of muddled paperwork as tall as a child, and it's nearly home time.",
    "options": [
        {
            "label": "Do it brilliantly",
            "description": "Be so good at it that they can't complain.",
            "critical_success": "You sort the whole box in an hour, with a colour for each kind. {boss} is so amazed that they stop being angry with you on the spot.",
            "success": "It's done, and done properly. {boss} can't find a single thing to moan about.",
            "mild_success": "You get through most of it. {boss} grunts, which is progress.",
            "mild_failure": "You're still there at bedtime with half to go. {boss} isn't surprised.",
            "failure": "You file the lot in the wrong order. {boss} seems almost happy.",
            "critical_failure": "The box tips into the shredder. {boss} fetches a witness.",
            "checks": {"job_performance": 1},
            "difficulty": "hard",
            "effects": {"job_performance": "+M", "stress": "+S"},
            "failure_effects": {"stress": 20},
            "performance_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-L"},
            "sets": {"cast": {"boss": "+2"}},
            "failure_sets": {"cast": {"boss": "-1"}},
        },
        {
            "label": "Have it out with them",
            "description": "Talk about the problem.",
            "critical_success": "It turns out to be one huge misunderstanding about a mug. You both well up. The box goes in the bin.",
            "success": "You talk it through like grown-ups and {boss} takes half the box.",
            "mild_success": "Nothing's settled, but {boss} has stopped smiling in that way.",
            "mild_failure": "{boss} says there's no problem, and adds a second box.",
            "failure": "You argue loudly. There is now a black mark in your work records.",
            "critical_failure": "You say what you really think, at full volume, in front of a visitor.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "performance_lost": {"failure": "-S", "critical_failure": "-L"},
            "sets": {"cast": {"boss": "+2"}},
            "failure_sets": {"cast": {"boss": "-1"}},
        },
        {
            "label": "Go home on time",
            "description": "The box will still be there.",
            "critical_success": "Overnight somebody else does it by mistake. {boss} can't prove a thing and you sleep wonderfully.",
            "success": "You leave on the dot and feel marvellous. {boss} can't actually stop you.",
            "mild_success": "You escape, though you feel eyes on your back.",
            "mild_failure": "{boss} is waiting by the door with the box.",
            "failure": "{boss} makes a careful note of the time and reads it out tomorrow.",
            "critical_failure": "You climb out of a window and land at {boss}'s feet.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "performance_lost": {"mild_failure": "-S", "failure": "-S", "critical_failure": "-M"},
            "failure_sets": {"cast": {"boss": "-1"}},
        },
        {
            "label": "Bring them a cake",
            "description": "Shameless, but it has worked on others.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_boss_arrives",
                                "outcome": "win",
                                "option": "make_friendly_small_talk",
                            },
                        ],
                    },
                    "success": "You've made a boss like you with biscuits before, so you put some on top. {boss} has two slices and the box can wait.",
                    "failure": "Biscuits worked on a boss once. Cake, it turns out, is different. {boss} says 'bribe', loudly.",
                },
            ],
            "critical_success": "It's their absolute favourite. {boss} melts, apologises and helps you with the box.",
            "success": "{boss} has two slices and suddenly the box can wait.",
            "mild_success": "{boss} eats the cake and halves the job.",
            "mild_failure": "{boss} is off cake. They hand you the box.",
            "failure": "{boss} sees a bribe and says so, loudly.",
            "critical_failure": "The cake has the one thing {boss} can't eat. They think it was on purpose.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "social": "+S", "stress": "-S"},
            "performance_lost": {"critical_failure": "-M"},
            "sets": {"cast": {"boss": "+2"}},
            "failure_sets": {"cast": {"boss": "-1"}},
        },
    ],
}
