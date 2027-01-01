# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_cult_curse [factions/after_faction_cult_curse.py]: embrace_the_curse on a loss (in 2 to 8 days)
# --- End of story links ---

# Trouble: the cult hates the character.

EVENT = {
    "id": "faction_cult_curse",
    "title": "You Have Been Mildly Cursed",
    "description": "A small wooden llama appears on your doorstep with a note: 'The Lesser Llama is disappointed in you.' Since then, everything has been very slightly wrong. Your toast lands butter-side down. Your socks are always damp. Your phone autocorrects 'hello' to 'llama'.\n\nThe cult has cursed you. Mildly, but persistently.",
    "faction": "cult",
    "conditions": {"rep": {"cult": {"max": -4}}},
    "weight": 2,
    "options": [
        {
            "label": "Make an offering to the Lesser Llama",
            "description": "A small one. It's a lesser llama.",
            "critical_success": "You leave a modest carrot at the cult's door. The curse lifts at once, and the cult invites you to the potluck. All is forgiven.",
            "success": "The cult accepts your carrot. Your toast lands the right way up again.",
            "mild_success": "The curse weakens. Your socks are only damp on Tuesdays.",
            "mild_failure": "The carrot is the wrong kind. The curse gets a little worse.",
            "failure": "The cult says your offering is 'too great' and you've insulted the llama's humility.",
            "critical_failure": "You leave a whole llama-shaped cake. It's far too much. They curse you more.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"cult": "+4"}},
        },
        {
            "label": "Get a better curse-breaker",
            "description": "You know a woman who knows a woman.",
            "critical_success": "The curse-breaker sends the curse straight back. The cult has damp socks for a month, and they respect you now.",
            "success": "The curse is lifted. It costs a lot, but your toast is your own again.",
            "mild_success": "The curse is mostly gone. Your phone still says 'llama' sometimes.",
            "mild_failure": "The curse-breaker gets cursed too. You now owe her a favour.",
            "failure": "The curse-breaker makes it worse and charges you double.",
            "critical_failure": "The curse-breaker swaps your curse for a bigger one and charges you for both. It's a pyramid scheme.",
            "critical_failure_effects": {"happiness": -25},
            "money_lost": {"critical_failure": -150},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-M"},
            "failure_effects": {"money": "-M", "stress": "+M"},
        },
        {
            "label": "Embrace the curse",
            "description": "Damp socks build character.",
            "critical_success": "You lean into it so hard that the curse gets bored and leaves. The cult is strangely impressed.",
            "success": "You stop caring. The curse loses its power over you.",
            "mild_success": "It's annoying, but you learn to live with it. Damp socks are just socks.",
            "mild_failure": "The curse spreads to your umbrella. It now opens indoors only.",
            "failure": "The curse spreads to your friends. They're not happy about it.",
            "critical_failure": "The curse gets worse when ignored. Your shoelaces untie themselves every ten steps.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["declared_dead"]},
                    "success": "You've been officially dead. Damp socks hold no fear. The curse gives up, embarrassed.",
                    "failure": "The curse looks you up, finds you're deceased and moves on to your friends.",
                },
            ],
        },
        {
            "label": "Ask Bartholomew to put in a word",
            "description": "You and the llama go back.",
            "conditions": {
                "happened": [
                    {
                        "event": "wanted_sacred_llama",
                        "option": "give_him_a_nice_scratch",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "You scratch the spot. Bartholomew hums, the sky clears and the cult declares the curse a clerical error.",
            "success": "A scratch, a hum, and your toast lands the right way up.",
            "mild_success": "Bartholomew lifts most of it. Your socks stay damp.",
            "mild_failure": "He wants a second scratch, and a third, and a carrot.",
            "failure": "Bartholomew has been told about you. He spits.",
            "critical_failure": "He eats the little wooden llama, which makes it a much bigger curse.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"cult": "+4"}},
        },
    ],
}
