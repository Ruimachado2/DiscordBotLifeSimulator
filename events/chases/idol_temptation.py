# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   chase_idol_boulder_1 [chases/idol_boulder_1.py]: swap_it_for_a_bag_of_sand (next day)
# --- End of story links ---

# A chase (events/chases/): grab the idol and the boulder follows you
# over the next polls (chase_idol_boulder_1, then _2).

EVENT = {
    "id": "chase_idol_temptation",
    "title": "The Golden Idol",
    "description": (
        "The town museum has something new on show: a small golden idol (a little statue) on a stone stand, under a sign that says DO NOT TOUCH. Behind it, built into the wall to look real, is a very large, very round rock.\n\nThe guard is asleep. The idol is worth a fortune. The stand looks like it might set off a trap if the weight changes. It's probably just for show."
    ),
    "options": [
        {
            "label": "Swap it for a bag of sand",
            "conduct": "shifty",
            "description": "Same weight. Probably. Quick hands.",
            "critical_success": "A perfect swap. The idol's in your bag. Then: a click, a rumble, and the giant rock rolls out of the wall. You run. It follows you out of the museum and into the street.",
            "success": "You've got the idol! A click. A rumble. The rock is free and it's coming for you, out of the doors and down the high street.",
            "mild_success": "You grab the idol, but the sand bag splits. CLICK. The giant rock starts to roll. You run.",
            "mild_failure": "You make a mess of the swap and the idol stays where it was, but the stand clicks anyway. The rock doesn't care that you didn't get it. RUN.",
            "failure": "You drop the idol, the sand and your dignity. CLICK. RUMBLE. The rock is coming and you've got nothing to show for it.",
            "critical_failure": "You set off the trap, the alarm and the guard all at once. The rock rolls. The guard rolls. You run from both, with nothing.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"money": "+XL", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "chase_idol_boulder_1", "in_days": 1},
            "failure_followup": {"event": "chase_idol_boulder_1", "in_days": 1},
        },
        {
            "label": "Take a selfie with it",
            "description": "Close, but not touching. Technically.",
            "critical_success": "The best selfie of your life: you, the idol, the sleeping guard. Everyone online shares it. The museum asks to use it in their adverts.",
            "success": "A lovely picture. The idol seems to glint just for you.",
            "mild_success": "Slightly blurry, but you look great. The idol seems to disapprove.",
            "mild_failure": "Your elbow nearly touches the idol. Your heart nearly stops.",
            "failure": "The flash wakes the guard, who makes you delete it and leave.",
            "critical_failure": "The flash wakes the guard, who bans you from the museum for life. You're not sure that's legal.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Wake the guard and warn him",
            "key": "wake_the_guard_and_point_out_the_boulder",
            "description": "That giant rock is clearly not safe.",
            "critical_success": "The guard is horrified, the rock is removed, and the museum gives you free entry for a year and a special mug.",
            "success": "The guard thanks you and puts up a second sign. You feel very responsible.",
            "mild_success": "The guard grunts and goes back to sleep, but at least you tried.",
            "mild_failure": "The guard thinks you're trying to steal the boulder.",
            "failure": "The guard wakes in a fright and falls onto the trap. You both have to leave very quickly.",
            "critical_failure": "The guard wakes, blames you for everything, and sends you a bill for hurting his feelings.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Walk away",
            "text_variants": [
                {
                    "conditions": {"flags": ["escaped_a_chase"]},
                    "success": "The last time something chased you was quite enough. You leave. You hear later that someone else tried.",
                    "failure": "You dream about the idol every night for a week, and in each dream you're running again.",
                }
            ],
            "description": "Nothing good ever came from a golden idol.",
            "critical_success": "On the way out you find the gift shop is selling chocolate idols at half price. Best of both worlds.",
            "success": "You leave. You hear later that someone else tried. They're fine. Mostly.",
            "mild_success": "You leave, but you think about it all day.",
            "mild_failure": "You leave and immediately regret it.",
            "failure": "You dream about the idol every night for a week.",
            "critical_failure": "You dream about the GIANT ROCK every night for a week. You wake up running.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
