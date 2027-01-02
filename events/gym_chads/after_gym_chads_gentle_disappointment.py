# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   gym_chads_gentle_disappointment [gym_chads/gentle_disappointment.py]: say_you_ve_been_busy on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows gym_chads_gentle_disappointment, when "say_you_ve_been_busy" went badly.

EVENT = {
    "id": "after_gym_chads_gentle_disappointment",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["item_gym"],
    },
    "after": {
        "event": "gym_chads_gentle_disappointment",
        "option": "say_you_ve_been_busy",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Operation Less Busy",
    "description": "Telling the Gym Chads you'd been busy only made them sadder. They've decided it isn't your fault, it's your schedule, and three of them have arrived to **make you less busy**.",
    "options": [
        {
            "label": "Let them do your chores",
            "description": "Make some free time",
            "critical_success": "Your house has never been so clean. They even find loose change down the sofa and hand it over.",
            "success": "They wash, sweep and fold. You put your feet up.",
            "mild_success": "Everything's done, though your socks are now rolled into tiny dumbbells.",
            "mild_failure": "They ask what to do next every four minutes.",
            "failure": "They vacuum so hard that the vacuum cleaner gives up.",
            "critical_failure": "They lift the sofa to sweep under it and put it through the window.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"failure": "-S", "critical_failure": -170},
        },
        {
            "label": "Promise to come on Fridays",
            "description": "One day, never to be changed",
            "critical_success": "They're overjoyed. Fridays become the best part of your week, and you're never stronger.",
            "success": "A firm promise and a gentle handshake.",
            "mild_success": "They accept Fridays, and quietly add Saturdays too.",
            "mild_failure": "They want it in writing, with a witness.",
            "failure": "You say the wrong day and they make the sad faces again.",
            "critical_failure": "You promise, then yawn. Winston takes the yawn very personally.",
            "effects": {"fitness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"fitness": 1},
            "standing": {
                "critical_success": {"gym_chads": "+2"},
                "success": {"gym_chads": "+2"},
                "mild_success": {"gym_chads": "+1"},
                "failure": {"gym_chads": "-1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
        {
            "label": "Explain how you really feel",
            "description": "No more excuses",
            "critical_success": "You admit that the gym scared you a bit. They listen, hold your hand and everything is mended.",
            "success": "An honest chat. The tissues are put away.",
            "mild_success": "They understand, mostly, and give you a sticker.",
            "mild_failure": "It comes out wrong and sounds like you've found another gym.",
            "failure": "Desmond asks if it's something he did, and won't be told it isn't.",
            "critical_failure": "The whole circle sobs so much that the floor gets slippery and you fall.",
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"social": 1},
            "conduct": "honest",
            "standing": {
                "critical_success": {"gym_chads": "+2"},
                "success": {"gym_chads": "+1"},
                "critical_failure": {"gym_chads": "-1"},
            },
        },
    ],
}
