# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_idol_temptation [chases/idol_temptation.py]: swap_it_for_a_bag_of_sand (next day)
# May book:
#   chase_idol_boulder_2 [chases/idol_boulder_2.py]: any option except give_the_idol_back on a loss (next day)
# --- End of story links ---

# The idol chase, part one (after chase_idol_temptation).

EVENT = {
    "id": "chase_idol_boulder_1",
    "title": "The Giant Rock Is Still Coming",
    "description": (
        "CHASE. You've been running since yesterday. A giant round rock has followed you out of the museum, down the high street, through the park and twice round the roundabout. It does not get tired. It does not stop for traffic lights.\n\nIt's getting closer."
    ),
    "followup_only": True,
    "no_tokens": True,
    "options": [
        {
            "label": "Keep running",
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_a_chase"]},
                    "success": "You've been chased before: elbows in, don't look back. The rock rolls off into a field and stops, beaten.",
                    "failure": "Your experience tells you to turn left. Your experience is wrong. You climb a fence with the boulder grinding at your heels.",
                }
            ],
            "description": "Faster. Uphill, if possible. Giant rocks hate going uphill.",
            "critical_success": "You sprint up the steepest hill in town. The boulder slows, stops, and rolls gently back down into the duck pond. You're free!",
            "success": "You outrun it at last. It rolls off into a field and stops, beaten. You fall down, out of breath but alive.",
            "mild_success": "You run down a lane too narrow for it. It gets stuck. You get away, breathing hard.",
            "mild_failure": "You trip on the edge of the pavement. It's right behind you. You get up and keep running, limping. This isn't over.",
            "failure": "You run straight into a dead end and have to climb a fence with the boulder grinding at your heels. It's still coming.",
            "critical_failure": "You run into a lamp post. The rock does not stop to ask if you're all right, and it squashes you completely flat.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-M", "stress": 20},
            "failure_followup": {"event": "chase_idol_boulder_2", "in_days": 1},
            "deadly": "Flattened between a boulder and a lamp post",
        },
        {
            "label": "Hide in a phone box",
            "description": "It's round. You're clever. Wait for it to roll past.",
            "critical_success": "The boulder rolls straight past the phone box, round the corner and into the river. Splash. Gone. You ring your mum to tell her.",
            "success": "It rolls past without seeing you. Giant rocks have terrible eyesight. You wait an hour and go home.",
            "mild_success": "It stops outside the phone box, thinks, and rolls on. You've lost it.",
            "mild_failure": "It parks outside the phone box and waits. You climb out of the top as it nods off.",
            "failure": "It knocks the phone box over with you inside. You crawl out and run. It follows.",
            "critical_failure": "It rolls the phone box down the hill with you in it. You climb out, dizzy, and it's still behind you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": -15, "stress": "+M"},
            "failure_followup": {"event": "chase_idol_boulder_2", "in_days": 1},
        },
        {
            "label": "Put everything back",
            "key": "give_the_idol_back",
            "description": "Run to the museum, leave it all as you found it, and pay for the damage.",
            "critical_success": "You put everything back as it was and the boulder rolls quietly into its wall. The museum is so relieved they only charge you a little.",
            "success": "You put the idol (the little statue) neatly back on its stand, the rock stops at once, and the museum sends you a bill. The chase is over.",
            "mild_success": "The stand clicks back up. The rock goes back in the wall. The bill for the damage to the high street is enormous, but it's over.",
            "mild_failure": "The boulder stops, but only after flattening your bike. You pay for that too. It's over, at least.",
            "failure": "The boulder stops, and so does your bank account. It's over.",
            "critical_failure": "You put the idol back upside down. The rock does one last proud roll over your foot. Then it's over.",
            "checks": {"social": 1},
            "effects": {"money": "-L", "stress": "-M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Swing away with three arms",
            "description": "Lamp posts, gutters, washing lines.",
            "critical_failure": "Each hand thinks another is holding on.",
            "failure": "Your hands disagree about which way to go.",
            "mild_failure": "You swing in a full circle, back to the boulder.",
            "mild_success": "Two hands for the gutters, one to wave. You scrape clear.",
            "success": "You go hand over hand across the rooftops and lose the boulder.",
            "critical_success": "A display so fine that people applaud. You're free and famous on your street.",
            "conditions": {
                "flags": ["mut_third_arm"],
            },
            "checks": {
                "fitness": 1,
            },
            "failure_followup": {
                "event": "chase_idol_boulder_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Drop to all fours and run",
            "description": "The wolf in you is very good at this.",
            "critical_failure": "You stop to chase a cat and the boulder catches you.",
            "failure": "You catch a smell of sausages and lose your head.",
            "mild_failure": "You run in a big circle out of habit.",
            "mild_success": "You get away, panting, with a lot of hedge in your fur.",
            "success": "You leave the boulder standing. You're free.",
            "critical_success": "You run for the joy of it until you've forgotten you were being chased. So has everyone.",
            "conditions": {
                "form": "werewolf",
            },
            "checks": {
                "health": 1,
            },
            "failure_followup": {
                "event": "chase_idol_boulder_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
        {
            "label": "Simply outrun them",
            "description": "You've been training for exactly this.",
            "critical_failure": "You trip on your own lace and the boulder catches up.",
            "failure": "You go off far too fast and have to sit down.",
            "mild_failure": "You're quicker, but the boulder knows a short cut.",
            "mild_success": "A hard run, and you're clear.",
            "success": "You leave the boulder far behind, barely puffing.",
            "critical_success": "You're so fast that you lap the chase and cheer it on. Nobody can touch you.",
            "conditions": {
                "fitness": {
                    "min": 70,
                },
            },
            "difficulty": "easy",
            "checks": {
                "health": 1,
            },
            "failure_followup": {
                "event": "chase_idol_boulder_2",
                "in_days": 1,
            },
            "effects": {
                "happiness": "+L",
                "stress": "-M",
                "fitness": "+S",
            },
            "failure_effects": {
                "health": "-S",
                "stress": "+M",
            },
        },
    ],
}
