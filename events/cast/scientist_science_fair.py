# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_scientist_science_fair [cast/after_cast_scientist_science_fair.py]: stick_with_your_own_potato on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The crazy scientist 'helps' with a school science fair.

EVENT = {
    "id": "cast_scientist_science_fair",
    "title": "A Little Help With the Science Fair",
    "stages": ["teen"],
    "weight": 2,
    "conditions": {"cast": {"scientist": "met"}},
    "description": "The school science fair is on Friday and you have a potato and two wires. {scientist} leans over the fence, eyes shining.\n\n'A potato battery? Oh, we can do SO much better than that.'",
    "options": [
        {
            "label": "Let them supercharge the potato",
            "description": "What's the worst a potato can do?",
            "critical_success": "Your potato powers the whole school for an afternoon. You win first prize and the headteacher asks for your autograph.",
            "success": "The potato lights a bulb so bright the judges need sunglasses. You win a rosette.",
            "mild_success": "The potato hums, glows and gets a polite 'highly commended'.",
            "mild_failure": "The potato gets too excited and cooks itself before the judging.",
            "failure": "The potato explodes. The judges are wearing most of it.",
            "critical_failure": "The potato becomes self-aware, insults the headteacher and gets you both sent out.",
            "checks": {"intelligence": 1},
            "effects": {"academics": "+M", "happiness": "+M"},
            "failure_effects": {"academics": "-S", "stress": "+S"},
            "sets": {"cast": {"scientist": "+2"}},
            "failure_sets": {"cast": {"scientist": "-1"}},
        },
        {
            "label": "Ask them to teach you properly",
            "description": "Less bang, more learning.",
            "critical_success": "{scientist} turns out to be a wonderful teacher when nothing is on fire. Science finally makes sense, and it stays that way.",
            "success": "You learn how your potato actually works and explain it beautifully to the judges.",
            "mild_success": "You learn quite a lot about potatoes, and one thing about volts.",
            "mild_failure": "The lesson drifts on to time and custard. You're none the wiser.",
            "failure": "{scientist} gets cross that you don't know calculus, and you go to bed miserable.",
            "critical_failure": "You copy their notes exactly and your poster describes an illegal reactor. Friday is very long.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "academics": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"scientist": "+1"}},
            "failure_sets": {"cast": {"scientist": "-1"}},
        },
        {
            "label": "Stick with your own potato",
            "description": "It's your potato.",
            "critical_success": "Your honest little potato is the only exhibit that doesn't catch fire. You win by default, and gloriously.",
            "success": "The potato works. The judges like how calm it is.",
            "mild_success": "The bulb flickers once. It counts.",
            "mild_failure": "The potato does nothing. You say it's a control experiment.",
            "failure": "Someone eats your potato before the judging.",
            "critical_failure": "You wire it to the mains by mistake and take the school's lights out.",
            "checks": {"academics": 1},
            "effects": {"academics": "+S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
