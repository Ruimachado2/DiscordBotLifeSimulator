# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_leg_day_intervention [gym_chads/leg_day_intervention.py]: do_leg_day_right_now on a win (in 2 to 8 days)
# --- End of story links ---

# Follows gym_chads_leg_day_intervention, when "do_leg_day_right_now" went well.

EVENT = {
    "id": "after_gym_chads_leg_day_intervention",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "gym_chads_leg_day_intervention",
        "option": "do_leg_day_right_now",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Lighthouse Steps",
    "description": "You faced leg day in front of the whole ring, and your legs have only just forgiven you. Now Winston wants those legs for the Gym Chads' **sponsored climb up the lighthouse**, all two hundred steps of it.",
    "options": [
        {
            "label": "Climb the lot",
            "description": "Your legs are ready",
            "critical_success": "You reach the top first, to a tearful roar. The sponsors are so impressed that there's a little prize in it.",
            "success": "Two hundred steps, one glorious view and a flapjack.",
            "mild_success": "You make it, mostly by the handrail.",
            "mild_failure": "You stop at step ninety to admire the wall for a long while.",
            "failure": "Your legs stop at step forty and refuse all offers.",
            "critical_failure": "You get to the top in style, wave from the roof and then fall all the way back down. Bernadette says your legs looked very good all the way.",
            "effects": {"fitness": "+L", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "standing": {
                "critical_success": {"gym_chads": "+1"},
                "success": {"gym_chads": "+1"},
                "failure": {"gym_chads": "-1"},
            },
            "deadly": "Fell off the top of the climbing rope on leg day",
        },
        {
            "label": "Cheer from the bottom",
            "description": "Somebody has to hold the flapjacks",
            "critical_success": "Your cheering is so good that they say they couldn't have done it without you.",
            "success": "A lovely day of clapping and snacking.",
            "mild_success": "You cheer, but your voice goes by lunchtime.",
            "mild_failure": "You eat the climbers' flapjacks.",
            "failure": "They're sad you won't join them, and climb slowly, looking down.",
            "critical_failure": "You're handed Winston's bag to hold. It weighs as much as a calf and you go over with it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Sponsor someone instead",
            "description": "Help with your money",
            "critical_success": "You back Bernadette, who sprints up twice and gives you all the credit.",
            "success": "A small pledge, a big hug.",
            "mild_success": "You pledge per step and there are a lot of steps.",
            "mild_failure": "You pledge per step and Winston goes round again.",
            "failure": "Your coins scatter down the stairwell.",
            "critical_failure": "You put the decimal point in the wrong place and have promised far more than you meant.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": -150,
            },
        },
    ],
}
