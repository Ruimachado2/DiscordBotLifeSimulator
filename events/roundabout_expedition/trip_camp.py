# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_undergrowth [roundabout_expedition/trip_undergrowth.py]: any option (next day)
# Always books:
#   trip_mowers [roundabout_expedition/trip_mowers.py]: any option (next day)
# --- End of story links ---

# Roundabout expedition, part six: day two. A failure sends the
# companion home. Leads to trip_mowers.

EVENT = {
    "id": "trip_camp",
    "title": "Morale",
    "description": "Day two. It has been raining for far too long.\n\nYou can smell bacon from the services across the road. It's sixty metres away, and there's no way of getting there. Nobody has asked 'whose idea was this?' yet, but everybody wants to.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "trip_undergrowth",
    },
    "options": [
        {
            "label": "Find the last of the sandwiches",
            "description": "You were saving them for a disaster.",
            "conditions": {
                "flags": [
                    "trip_sandwiches",
                ],
            },
            "critical_success": "You find a slice of fruit cake at the bottom that you don't remember packing. It's still warm. Everyone present feels wonderful, and nobody discusses it.",
            "success": "You eat them slowly, in the rain, and nobody says anything because nobody needs to.",
            "mild_success": "Damp cheese and pickle has never been so welcome.",
            "mild_failure": "You count them twice. Something's been at the cheese ones and left a note of apology in the crumbs.",
            "failure": "They've been slept on. By you. For some reason that makes it worse.",
            "critical_failure": "You get them out with a flourish, straight into the fire.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "-trip_sandwiches",
                    "trip_high_spirits",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_sandwiches",
                    "-trip_high_spirits",
                ],
            },
        },
        {
            "label": "Talk it over honestly",
            "description": "'I don't know where we are. I'm glad you're here.'",
            "conduct": "honest",
            "conditions": {
                "flags": [
                    "trip_company",
                ],
            },
            "critical_success": "They tell you why they really came. You won't repeat it. You'd both walk through a wall for each other now, or at least a hedge.",
            "success": "They say they knew you were lost, and came anyway. You walk on feeling proud.",
            "mild_success": "Now you understand each other better. It's still raining.",
            "mild_failure": "They're very nice about it. They say they have something else to do. They follow the smell of bacon, and you're on your own.",
            "failure": "You say 'I don't know where we are', and that's as far as you get. You're on your own.",
            "critical_failure": "You're so honest about how lost you are that your companion shakes your hand, walks ten steps and is at home. You're on your own.",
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
                    "trip_high_spirits",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_company",
                    "-trip_with_sue",
                    "-trip_with_pemberton",
                    "-trip_with_bernadette",
                    "-trip_with_gerald",
                    "-trip_with_stranger",
                ],
            },
        },
        {
            "label": "Sing something",
            "description": "Loudly, for the bacon.",
            "critical_success": "The rain stops so that it can hear. You set off with the sun on your back.",
            "success": "The third time round, something in the trees comes in on the chorus. It's flat, but it's trying.",
            "mild_success": "It's a good song for walking to. It has a lot of verses.",
            "mild_failure": "You sing the walking song, and the rain joins in on the wrong beat. Anybody still with you says they'll 'catch you up'. They won't.",
            "failure": "You only know one song, and it's an advert. If you had company, they've remembered something they left switched on at home.",
            "critical_failure": "You sing for an hour. If anybody was with you, they aren't now. The rain has got heavier, on purpose.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": [
                    "trip_high_spirits",
                ],
            },
            "failure_sets": {
                "flags": [
                    "-trip_company",
                    "-trip_with_sue",
                    "-trip_with_pemberton",
                    "-trip_with_bernadette",
                    "-trip_with_gerald",
                    "-trip_with_stranger",
                ],
            },
        },
        {
            "label": "Make everyone march",
            "description": "Leaders lead.",
            "critical_success": "You march so well that the undergrowth falls in behind you. You've covered a day's walk by lunch.",
            "success": "Left, right, left, right. By noon you've gone further than anyone has since 1983.",
            "mild_success": "It isn't fun, but it's forwards.",
            "mild_failure": "You march round a tree, twice, before anyone tells you. Then there's no one to tell you.",
            "failure": "You blow a whistle. You didn't have a whistle. If you had company, they've gone, and it may be their whistle.",
            "critical_failure": "You march out in front with your chin up. When you look back there's a wide, empty path and a single glove.",
            "checks": {
                "fitness": 1,
                "stress": -1,
            },
            "effects": {
                "fitness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "failure_sets": {
                "flags": [
                    "-trip_company",
                    "-trip_with_sue",
                    "-trip_with_pemberton",
                    "-trip_with_bernadette",
                    "-trip_with_gerald",
                    "-trip_with_stranger",
                    "-trip_high_spirits",
                ],
            },
        },
    ],
}
