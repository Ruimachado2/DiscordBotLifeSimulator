# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_invent_queue_sensor [inventions/after_invent_queue_sensor.py]: sell_it_to_the_supermarket on a loss (in 2 to 8 days)
# --- End of story links ---

# The Queue Sensor

EVENT = {
    "id": "invent_queue_sensor",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Queue Sensor",
    "description": (
        "You have made a little gadget that tells you which supermarket queue will be quickest. It "
        "uses a tape measure, a stopwatch, a sensor taken from a doorbell and a small amount of "
        "guesswork.\n\n"
        "You are standing at the tills. It beeps at queue four. Queue four contains a man with "
        "a trolley full of loose coins."
    ),
    "options": [
        {
            "label": "Trust the sensor",
            "description": "It has the numbers.",
            "critical_success": "Queue four moves like lightning. The man's coins turn out to be a lovely collection that he pays for in one go. You are out in a minute.",
            "success": "You glide through the till faster than anyone else. You feel like a genius.",
            "mild_success": "You are out in a reasonable time, though not the fastest. The sensor beeps in satisfaction.",
            "mild_failure": "The man needs a price check on every coin. You wait a bit longer than the people next door.",
            "failure": "The till breaks down and you are stuck for twenty minutes. The sensor beeps cheerfully throughout.",
            "critical_failure": "The man pays in coins, then a manager calls security about a missing till, and you are there for an hour.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "super_ghost_queue_jumper"}]},
                    "success": "It beeps you past a faint grey coat at the front of queue four. You've met. It nods.",
                    "failure": "Queue four is the ghost. It has been paying with the same 1962 coins for twenty minutes.",
                    "critical_success": "The ghost from the post office waves you in ahead of it. 'No hard feelings,' it says. You're out in seconds.",
                }
            ],
        },
        {
            "label": "Sell it to the supermarket",
            "description": "They have queues. You have the answer.",
            "critical_success": "The supermarket installs it in every store and names you 'Queue Consultant'. The pay is lovely and so is the staff discount.",
            "success": "The manager buys ten units and you make a tidy sum. He asks if it can tell him why the tills are slow.",
            "mild_success": "They are polite but want to run a trial that will last six years.",
            "mild_failure": "The manager says they have a system already, which is a man named Dave.",
            "failure": "The sensor beeps at the manager every time he walks past. He asks you to leave.",
            "critical_failure": "It beeps at the security guard and he takes it away as evidence. The paperwork costs you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Pick your own queue",
            "description": "Instinct is a good sensor too.",
            "critical_success": "You pick a queue that is only just the shortest and the sensor sulks. You feel like a legend.",
            "success": "You choose well, and chuckle at the sensor's beeps. A small win for human wisdom.",
            "mild_success": "Your queue is fine, and not much slower than the sensor would have found.",
            "mild_failure": "You choose queue two, which moves slowly because of a talkative customer.",
            "failure": "You pick the queue with a very chatty person and hear about their hernia.",
            "critical_failure": "You pick the queue with a man buying forty identical jars. Each one is checked.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "You choose well, and glide past {neighbour}, stuck in queue four.",
                    "failure": "You pick the queue with {neighbour} in it and hear about their hernia, then their hedge.",
                }
            ],
        },
        {
            "label": "Lend it to a stranger",
            "description": "Spread the joy of speed.",
            "critical_success": "The stranger zips through the till, beams at you and later tells their entire street. You are an unofficial queue saint.",
            "success": "They are delighted and offer you a biscuit from their bag. A good deed done.",
            "mild_success": "They use it, say 'huh' and return it. You'll take the 'huh'.",
            "mild_failure": "They choose the wrong queue and blame the gadget. You get a stern look.",
            "failure": "They walk off with it, and the sensor beeps all the way to the bus stop.",
            "critical_failure": "They sell it online for a tenner and the new owner sends you a complaint about it.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
