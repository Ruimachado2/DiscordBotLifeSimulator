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
        "The town museum has a new exhibit: a small golden idol on a stone stand, "
        "under a sign that says DO NOT TOUCH. Behind it, built into the wall for "
        "'authenticity', is a very large, very round boulder.\n\n"
        "The guard is asleep. The idol is worth a fortune. The stand looks like it "
        "might be some kind of pressure plate. Probably just decorative."
    ),
    "options": [
        {
            "label": "Swap it for a bag of sand",
            "conduct": "shifty",
            "description": "Same weight. Probably. Quick hands.",
            "critical_success": "A perfect swap. The idol's in your bag. Then: a click, a rumble, and the boulder rolls out of the wall. You run. It follows you out of the museum and into the street.",
            "success": "You've got the idol! A click. A rumble. The boulder's loose and it's coming for you, out the doors and down the high street.",
            "mild_success": "You grab the idol, but the sand bag splits. CLICK. The boulder starts to roll. You run.",
            "mild_failure": "You fumble the swap and the idol stays put, but the stand clicks anyway. The boulder doesn't care that you didn't get it. RUN.",
            "failure": "You drop the idol, the sand and your dignity. CLICK. RUMBLE. The boulder is coming and you've got nothing to show for it.",
            "critical_failure": "You trip the plate, the alarm and the guard at once. The boulder rolls. The guard rolls. You run from both, empty-handed.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"money": "+XL", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "chase_idol_boulder_1", "in_days": 1},
            "failure_followup": {"event": "chase_idol_boulder_1", "in_days": 1},
        },
        {
            "label": "Take a selfie with it",
            "description": "Close, but not touching. Technically.",
            "critical_success": "The best selfie of your life: you, the idol, the sleeping guard. It goes viral. The museum asks to use it in their adverts.",
            "success": "A lovely picture. The idol seems to glint just for you.",
            "mild_success": "Slightly blurry, but you look great. The idol looks a bit judgemental.",
            "mild_failure": "Your elbow nearly touches the idol. Your heart nearly stops.",
            "failure": "The flash wakes the guard, who makes you delete it and leave.",
            "critical_failure": "The flash wakes the guard, who bans you from the museum for life. You're not sure that's legal.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Wake the guard and point out the boulder",
            "description": "This is clearly a safety issue.",
            "critical_success": "The guard is horrified, the boulder is removed, and the museum gives you a free annual pass and a commemorative mug.",
            "success": "The guard thanks you and puts up a second sign. You feel very responsible.",
            "mild_success": "The guard grunts and goes back to sleep, but at least you tried.",
            "mild_failure": "The guard thinks you're trying to steal the boulder.",
            "failure": "The guard wakes in a fright and falls onto the pressure plate. You both have to leave very quickly.",
            "critical_failure": "The guard wakes, blames you for everything, and sends you a bill for 'emotional damage'.",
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
            "critical_failure": "You dream about the BOULDER every night for a week. You wake up running.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
