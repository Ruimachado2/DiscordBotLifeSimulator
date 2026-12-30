# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_town_bellweather_machine [townsfolk/after_town_bellweather_machine.py]: build_phase_two on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_town_bellweather_machine, when "build_phase_two" went badly.

EVENT = {
    "id": "then_town_bellweather_machine",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_town_bellweather_machine",
        "option": "build_phase_two",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Last Pram",
    "description": "**Phase two of Mrs Bellweather's machine went wrong.** You find her on your step without her spanner, holding one small pram wheel, saying perhaps she'll give up inventing and take up sitting.",
    "options": [
        {
            "label": "Talk her round",
            "description": "Every genius has off days",
            "critical_success": "She leaps up, sketches something brilliant on your doorstep and insists you take the first profits.",
            "success": "She cheers up and takes the wheel home with purpose.",
            "mild_success": "She'll give it one more week.",
            "mild_failure": "You say the wrong thing about prams.",
            "failure": "She agrees with everything you say about giving up, which you didn't say.",
            "critical_failure": "You're so rousing that she starts phase three in your hallway, now.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Build her something tiny",
            "description": "A wheel that spins",
            "critical_success": "Your little gadget butters toast. She's overjoyed, and it's honestly the best toast you've had.",
            "success": "It goes round. She claps.",
            "mild_success": "It goes round once.",
            "mild_failure": "She points out, kindly, that it's just a wheel.",
            "failure": "It flies off into the hydrangeas.",
            "critical_failure": "It spins up, takes off and goes through a window you now owe for.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sit with her",
            "description": "Teach her to sit",
            "critical_success": "You sit together till sunset and it's so peaceful that you both feel mended.",
            "success": "A calm hour and a bag of humbugs.",
            "mild_success": "She sits well for ten minutes, then fidgets.",
            "mild_failure": "She starts inventing a better step.",
            "failure": "The step is cold and so is the conversation.",
            "critical_failure": "She dismantles your boot scraper while you're not looking.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
