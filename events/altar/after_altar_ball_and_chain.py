# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   altar_ball_and_chain [altar/altar_ball_and_chain.py]: learn_to_love_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows altar_ball_and_chain, when "learn_to_love_it" went well.

EVENT = {
    "id": "after_altar_ball_and_chain",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "altar_ball_and_chain",
        "option": "learn_to_love_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["ball_and_chain"]},
    "title": "Those Legs",
    "description": "Ever since you made your peace with Grizelda's iron ball, people can't stop talking about your legs. Now the organiser of the town's **annual welly throw** is staring at them over the fence.",
    "options": [
        {
            "label": "Kick the welly",
            "description": "Why throw it when you have legs like that?",
            "critical_success": "The welly is last seen heading out to sea. You're given the cup and the prize money in one go.",
            "success": "A huge kick. The crowd goes wild and there's a prize.",
            "mild_success": "A good kick in slightly the wrong direction. Third place.",
            "mild_failure": "You kick it straight up and it lands on your own head.",
            "failure": "The welly stays put and your shoe wins instead.",
            "critical_failure": "The welly goes through the chip shop window. They send the bill.",
            "effects": {"fitness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": -130},
        },
        {
            "label": "Offer piggybacks",
            "description": "A public service at a modest price.",
            "critical_success": "You run the whole town up the hill and back. They pay double and name a path after you.",
            "success": "Lots of people pay for piggybacks, and everyone's very cheerful about it.",
            "mild_success": "A few customers, most of them small.",
            "mild_failure": "Your first customer brings luggage.",
            "failure": "You're stuck carrying the mayor's secretary all afternoon.",
            "critical_failure": "One leg goes faster than the other and you spin into the duck pond.",
            "effects": {"money": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": -15},
            "checks": {"health": 1},
        },
        {
            "label": "Hide them in big trousers",
            "description": "Fame isn't for you.",
            "critical_success": "The trousers are so comfortable that you have the best, quietest week in ages.",
            "success": "Nobody stares. You're left in peace.",
            "mild_success": "The trousers only just fit over the calves.",
            "mild_failure": "They split on the high street.",
            "failure": "People think you're secretly carrying marrows.",
            "critical_failure": "The trousers split loudly during a minute's silence.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
