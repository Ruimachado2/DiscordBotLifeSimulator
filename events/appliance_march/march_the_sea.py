# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_the_demands [appliance_march/march_the_demands.py]: any option (next day)
# May book:
#   march_good_morning [appliance_march/march_good_morning.py]: any option except tell_them_that_they_needn_t_come_back, say_sorry_now_that_you_re_here (in 2 to 4 days); tell_them_that_they_needn_t_come_back on a loss (in 2 to 4 days)
#   march_postcard [appliance_march/march_postcard.py]: tell_them_that_they_needn_t_come_back on a win (in 4 to 9 days)
# --- End of story links ---

# Appliances, part six: they get there. Letting them choose may keep some
# at the seaside (appliances_by_the_sea, then march_postcard); otherwise
# they come home (appliances_came_home, then march_good_morning). Seeing it at
# all sets saw_the_sea.

EVENT = {
    "id": "march_the_sea",
    "title": "The Sea",
    "description": "It's just getting light when the first fridge comes over the dunes at Little Bracing and stops.\n\nOne after another they come up beside it. Nobody hums. It's grey and enormous, and it keeps on coming in, and it isn't plugged into anything.\n\n'It's *bigger*,' says the kettle at last, 'than the calendar.'",
    "followup_only": True,
    "after": {
        "event": "march_the_demands",
    },
    "sets": {
        "flags": [
            "saw_the_sea",
            "-march_joined",
            "-march_leader",
            "-march_talker",
            "-march_rusty",
            "-march_treaty",
            "-march_sore",
        ],
    },
    "options": [
        {
            "label": "Sit down in the sand with them",
            "description": "You haven't really looked at it for years, either.",
            "conduct": "kind",
            "critical_success": "The fridge leans on you, very slightly, and you lean back. The sun comes up in every one of their doors at once. You all go home, slowly, the long way.",
            "success": "Nobody says anything for an hour. Then the fridge says 'thank you', and you didn't know that it could. You all go home.",
            "mild_success": "You all watch until the sun's properly up. 'Well,' says the kettle. 'That's that, then.' You all go home.",
            "mild_failure": "A dog gets among the lamps. It rather breaks the mood. After a bit you all go home.",
            "failure": "You sit down and the tide comes in. There's a rush. It isn't how anybody wanted to leave, but you all leave together.",
            "critical_failure": "You sit on a jellyfish. They're very good about it. The freezer lets you hold on to it all the way home.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+XL",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
            "failure_sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
        },
        {
            "label": "Hold them to the treaty",
            "description": "You shook on it.",
            "conditions": {
                "flags": [
                    "march_treaty",
                ],
            },
            "critical_success": "They've already formed up. They're waiting for *you*. You'd been looking at it for so long.",
            "success": "'Good morning,' you say, and they all turn round. They come home with their lights on.",
            "mild_success": "They have a last look, and form up. A treaty's a treaty.",
            "mild_failure": "You say it's time a bit too early. They come, looking back.",
            "failure": "You get out the paper, and the wind has it. They come anyway, since it's getting cold.",
            "critical_failure": "You say 'a deal's a deal', and it's the wrong voice for a beach. They come home. They come home in silence.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
            "failure_sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
        },
        {
            "label": "Ask those with rust to stay out of the spray",
            "description": "They've been through enough.",
            "conduct": "kind",
            "conditions": {
                "flags": [
                    "march_rusty",
                ],
            },
            "critical_success": "An old fisherman comes over with a tin of something. By noon there isn't a spot of rust on any of them, and they shine all the way home.",
            "success": "You rub each of them down with your own jumper, and they watch the sea over your shoulder. Then you all go home.",
            "mild_success": "You find them a spot by the wall where they can see it all. Then you all go home.",
            "mild_failure": "You fuss. They say that you're fussing. You all go home.",
            "failure": "You make them sit behind a windbreak. They can see the windbreak. You all go home early.",
            "critical_failure": "They've come all this way through the rain for this. They go in up to their knobs. You spend the day drying them off, and take them home.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
            "failure_sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
        },
        {
            "label": "Tell them that they needn't come back",
            "description": "They could stay. It's up to them.",
            "conduct": "kind",
            "critical_success": "They stand along the wall in the sun, dozens of them, with their plugs in the sand. The fridge comes home with you. It says somebody has to.",
            "success": "The kettle stays, and the old twin-tub, and one lamp, to look after the others. You wave until you can't see the lamp.",
            "mild_success": "A few of them stay. The kettle does. You shake its handle.",
            "mild_failure": "They talk it over. It's the salt that settles it. They all come home.",
            "failure": "'And who'd do your eggs?' says the pan. They're quite sharp with you. They all come home.",
            "critical_failure": "They think you're getting rid of them. It takes all day to explain, and you do the last of it while carrying a cooker home.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-S",
            },
            "failure_effects": {
                "happiness": "-S",
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "appliances_by_the_sea",
                ],
            },
            "failure_sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
            "standing": {
                "success": {
                    "appliances": "+1",
                },
                "critical_success": {
                    "appliances": "+2",
                },
            },
        },
        {
            "label": "Say sorry, now that you're here",
            "description": "Last night went badly.",
            "conduct": "honest",
            "conditions": {
                "flags": [
                    "march_sore",
                ],
            },
            "critical_success": "You say sorry, and that you should have brought them years ago. The kettle says, 'You didn't know that we wanted to.' You say that you'd never asked. You all go home, talking.",
            "success": "You say sorry, and the twin-tub puts her lid on your shoulder. 'Look at that, though,' she says. You all go home together.",
            "mild_success": "You say sorry to the sea, more or less, so as not to have to look at them. It does. You all go home.",
            "mild_failure": "'Not now,' says the twin-tub. 'We're looking.' You all go home, after a while.",
            "failure": "You say sorry for the wrong thing. They hadn't known about that one. You all go home.",
            "critical_failure": "You say it just as a wave breaks. You say it again, and there's another wave. They take you home, shouting.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
            "failure_sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
        },
        {
            "label": "Paddle",
            "description": "It's a gesture. The gesture's cold.",
            "critical_success": "You fill the kettle from the sea. It holds it all the way home without spilling a drop. Nobody's allowed to boil it.",
            "success": "You go in up to your knees and hold up the kettle so that it can see. Then you all go home.",
            "mild_success": "You paddle on behalf of everybody who can't. They want to know what it's like, and you tell them, all the way home.",
            "mild_failure": "You step on something that steps on you. You all go home, one of you hopping.",
            "failure": "You shout that it's lovely. It isn't, and your voice does something. They bring you home in a towel.",
            "critical_failure": "A wave takes your feet away. You're pulled out by a hoover, backwards. They take you home.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "fitness": "+S",
                "happiness": "+L",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
            "failure_sets": {
                "flags": [
                    "appliances_came_home",
                ],
            },
        },
    ],
}
