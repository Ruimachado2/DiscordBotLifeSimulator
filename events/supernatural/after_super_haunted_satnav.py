# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_haunted_satnav [supernatural/haunted_satnav.py]: teach_him_modern_roads on a win (in 2 to 8 days)
# May book:
#   then_super_haunted_satnav [supernatural/then_super_haunted_satnav.py]: let_him_plan_the_route on a win (in 2 to 8 days)
# --- End of story links ---

# Follows super_haunted_satnav, when "teach_him_modern_roads" went well.

EVENT = {
    "id": "after_super_haunted_satnav",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "super_haunted_satnav",
        "option": "teach_him_modern_roads",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "Mr Pembleton Wants a Day Out",
    "description": "**You taught Mr Pembleton, your Victorian sat nav, about modern roads**, and he has been unbearable with excitement ever since. He would now like to be taken on an expedition, on foot, to see a roundabout in person.",
    "options": [
        {
            "label": "Tour the finest roundabout",
            "description": "Make a day of it.",
            "critical_success": "He recites a poem to the roundabout that draws a crowd, and you've never had a better walk.",
            "success": "A glorious afternoon. He calls every exit by name.",
            "mild_success": "You see the roundabout. It rains on it, and on you.",
            "mild_failure": "He insists on going round it nine times and your feet complain.",
            "failure": "You get lost following his idea of a shortcut through a hedge.",
            "critical_failure": "He declares the roundabout a public insult and shouts at it until you're asked to move on.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Let him plan the route",
            "description": "Trust your pupil.",
            "critical_success": "His route is flawless and takes in a bakery he approves of. You learn a heap of local history.",
            "success": "He gets you there and back with only one mention of cholera.",
            "mild_success": "The route works, apart from a stretch through a car wash.",
            "mild_failure": "He plans it from an 1874 map and a modern one at once, and averages them.",
            "failure": "You end up at the site of a tannery that is now a carpet warehouse.",
            "critical_failure": "He leads you to the middle of a field and declares it the high street.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Put him in a pocket and rest",
            "description": "Another day, sir.",
            "critical_success": "He composes an ode to your pocket and leaves you in peace all afternoon.",
            "success": "He accepts with a bow you can't see.",
            "mild_success": "He sighs heavily, but only every ten minutes.",
            "mild_failure": "He gives directions to the inside of your pocket.",
            "failure": "He sings music hall songs from your coat until you give in.",
            "critical_failure": "He sets off his alarm in the queue at the chemist and announces your ailments.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-XS"},
        },
    ],
}
