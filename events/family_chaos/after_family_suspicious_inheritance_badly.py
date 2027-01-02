# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_suspicious_inheritance [family_chaos/suspicious_inheritance.py]: just_make_him_a_cup_of_tea on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows family_suspicious_inheritance, when "just_make_him_a_cup_of_tea" went badly.

EVENT = {
    "id": "after_family_suspicious_inheritance_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_suspicious_inheritance",
        "option": "just_make_him_a_cup_of_tea",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Extra Tea Lessons",
    "description": "The tea you made for Great-Uncle Bartholomew went so badly that the lighthouse is not coming to you. Being recently dead, he has plenty of time on his hands, and he has **signed you up for a tea-making course** at the village hall. He's sitting in the front row.",
    "options": [
        {
            "label": "Take it seriously",
            "description": "Learn to brew properly, notes and all.",
            "critical_success": "Your final cup makes him close his eyes and hum. He pins a rosette on you and floats off, completely at peace.",
            "success": "You pass with a warm pot and a nod from the front row.",
            "mild_success": "You only just pass. He calls it 'drinkable, for the living'.",
            "mild_failure": "You leave all the tea too long and it goes bitter. He books you in for another week.",
            "failure": "You forget to warm the pot and he groans for the whole lesson.",
            "critical_failure": "The teapot cracks, the instructor weeps and you have to pay for a new one.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Bring a flask you made earlier",
            "description": "Smuggle in somebody else's excellent tea.",
            "critical_success": "He declares it the finest cup of his life or death and gives you a gold sovereign from his sock.",
            "success": "He's delighted and signs your certificate on the spot.",
            "mild_success": "He drinks it, raising one eyebrow, but signs.",
            "mild_failure": "He spots the flask lid in your cup. You get a long stare.",
            "failure": "He recognises the brew from the cafe and tells the whole class.",
            "critical_failure": "He accuses you of cheating with tea so loudly that the hall windows rattle, and you're thrown off the course.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Tell him to make his own",
            "description": "Stand up and hand him the kettle.",
            "critical_success": "He makes a pot, finds it dreadful and apologises to you with tears in his eyes.",
            "success": "He has a go and admits it's harder than it looks. The course is cancelled.",
            "mild_success": "He sulks, but lets you leave early.",
            "mild_failure": "He makes it beautifully and lectures you on every step.",
            "failure": "His hands go straight through the kettle and everyone blames you.",
            "critical_failure": "He howls so hard that every cup in the hall shatters, and the caretaker hands you the bill.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
