# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fitness_shake_in_the_pipes [fitness/shake_in_the_pipes.py]: pour_it_down_the_sink on a loss (in 5 to 14 days)
# --- End of story links ---

# The Protein Shake Is Talking

EVENT = {
    "id": "fitness_sentient_shake",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Protein Shake Is Talking",
    "description": (
        "You bought an off-brand protein powder called MEGAGAINZ from a "
        "market stall. You shake it up and it shakes back.\n\n"
        "'Drink me,' says the shake, in a deep, motivational voice, 'and we shall become ENORMOUS together.'"
    ),
    "options": [
        {
            "label": "Drink it",
            "description": "It said please. Sort of.",
            "critical_success": "You feel incredible. You lift the sofa with one hand. The shake's voice now lives in your head and cheers you on every rep.",
            "success": "It tastes like strawberries and ambition. You're stronger by the afternoon.",
            "mild_success": "You feel a little stronger and a little haunted by a quiet voice saying 'one more'.",
            "mild_failure": "It tastes of chalk and regret. The voice in your stomach is disappointed in you.",
            "failure": "Your stomach and the shake have a long argument. Your stomach wins, loudly, all night.",
            "critical_failure": "You turn faintly green and glow in the dark for a week. The voice says this is 'phase one'.",
            "checks": {"health": 1},
            "effects": {"fitness": "+M", "health": "+S"},
            "failure_effects": {"health": "-M"},
            "sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Become its gym buddy instead",
            "description": "It can't lift. You can carry it.",
            "critical_success": "You carry the shake to the gym and it coaches you to a personal best. People ask who your trainer is. You point at the bottle.",
            "success": "The shake sits on the bench and shouts encouragement. Best workout you've had.",
            "mild_success": "It's motivating, though the shake keeps calling you 'small one'.",
            "mild_failure": "The gym staff ask you to stop talking to your drink.",
            "failure": "The shake shouts so loudly someone calls security. Both of you are banned.",
            "critical_failure": "The shake picks a fight with a bodybuilder. You have to fight him. Badly.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+S", "happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-S"},
            "critical_success_sets": {"flags": ["mood_pumped"]},
        },
        {
            "label": "Pour it down the sink",
            "description": "Drinks shouldn't talk.",
            "critical_success": "It goes down the drain shouting 'I'LL BE BACK, AND I'LL BE HUGE'. Peace returns. You treat yourself to normal milk.",
            "success": "Down it goes, with a dramatic gurgle. Problem solved.",
            "mild_success": "It's gone, though the sink now flexes occasionally.",
            "mild_failure": "The drain starts making motivational sounds at night.",
            "failure": "The shake climbs back up the plughole. It's angry. It's had a workout.",
            "critical_failure": "The whole street's drains start shouting 'LIFT!'. The water board traces it back to you.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sell it back at the market",
            "conduct": "selfish",
            "description": "Somebody will pay good money for a talking shake.",
            "critical_success": "A bodybuilder buys it for a fortune and they become best friends. They send you a postcard: both enormous.",
            "success": "You sell it to a curious gym owner for more than you paid.",
            "mild_success": "You get your money back, just about. The shake waves you off.",
            "mild_failure": "Nobody believes it talks. It refuses to talk for anyone but you.",
            "failure": "The stall owner refuses a refund and sells you a second, louder tub.",
            "critical_failure": "Trading standards turn up. The shake testifies against you, and the fine takes your breath away.",
            "money_lost": {"critical_failure": -130},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
    ],
}
