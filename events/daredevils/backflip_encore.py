# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_backflip_boast [daredevils/backflip_boast.py]: do_the_backflip on a win (in 3 days)
# --- End of story links ---

# After the backflip at the party, everyone wants bigger and higher.

EVENT = {
    "id": "dare_backflip_encore",
    "title": "Do It Off Something Higher",
    "description": (
        "Word of {name}'s backflip has spread. Now people stop you in the street. 'Do one off "
        "the bandstand,' they say. 'Off the war memorial. Off the multi-storey car park.' Your "
        "mates have arranged a crowd at the bandstand on Saturday. There's a banner.\n\n"
        "The banner has your face on it. Doing a backflip. It is not a modest banner."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Backflip off the bandstand roof",
            "description": "Give the people what they came for.",
            "critical_success": "A magnificent flip off the roof, a perfect landing and a crowd that won't stop cheering. The council puts up a little plaque.",
            "success": "You land it in front of the whole town. Pure glory.",
            "mild_success": "You land it on your bottom. The crowd forgives you. It's still a backflip.",
            "mild_failure": "You land on the brass band's tuba.",
            "failure": "You land on the bandstand steps, hard.",
            "critical_failure": "The bandstand is much taller than the sofa.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+XL"},
            "failure_effects": {"health": "-XL"},
            "standing": {"critical_success": {"council": "+1"}},
            "deadly": "Did an encore backflip off the bandstand roof",
        },
        {
            "label": "Backflip off a small bench",
            "description": "It's still a stage. It's just a low one.",
            "critical_success": "A crisp flip off the bench. The crowd decides the height doesn't matter. Hero.",
            "success": "A good flip off the bench. Some boos, but mostly cheers.",
            "mild_success": "A wobbly flip. The crowd claps politely.",
            "mild_failure": "You land on the bench you jumped off.",
            "failure": "You land on a pigeon, then the path.",
            "critical_failure": "You land on the pigeon's friends, who retaliate.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Backflipped off a park bench onto the path",
        },
        {
            "label": "Announce your retirement",
            "description": "Go out on top. One flip, one legend.",
            "critical_success": "Your retirement speech brings the crowd to tears. You're carried home on shoulders.",
            "success": "The crowd respects it. One flip, a perfect career.",
            "mild_success": "Some grumbles, but people get it.",
            "mild_failure": "The crowd boos. Somebody takes down the banner.",
            "failure": "The crowd boos and throws their programmes.",
            "critical_failure": "The crowd demands a refund. You hadn't charged anything, but you pay anyway.",
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Teach the crowd to do safe forward rolls",
            "description": "A public service.",
            "critical_success": "Fifty people do forward rolls on the grass. It's beautiful. The local paper calls it 'the Great Roll'.",
            "success": "Lots of people join in. A happy, silly afternoon.",
            "mild_success": "A few kids join in. The rest go home.",
            "mild_failure": "Nobody joins in. You roll alone.",
            "failure": "You roll into the duck pond in front of everyone.",
            "critical_failure": "Someone sues you for a sprained wrist.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "health": "-S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
