# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   rebel_pigeon_tattoo_stirs [adolescence/pigeon_tattoo_stirs.py]: get_the_pigeon on a win (in 25 to 80 days)
# --- End of story links ---

# The Tattoo in the Shed

EVENT = {
    "id": "rebel_shed_tattoo",
    "stages": ["teen", "young_adult"],
    "title": "The Tattoo in the Shed",
    "description": (
        "A man called Dez does tattoos in his garden shed. He doesn't ask "
        "for ID. He doesn't ask for anything, really. He just looks at you "
        "and says, 'A pigeon. You want a pigeon.'\n\n"
        "His last customer's tattoo is still on display. It blinks."
    ),
    "options": [
        {
            "label": "Get the pigeon",
            "description": "Dez knows best.",
            "critical_success": "The pigeon is a masterpiece. It coos softly when you're sad and pecks at people who are rude to you.",
            "success": "A lovely little pigeon on your shoulder. Your friends are jealous. Your mum is speechless.",
            "mild_success": "It's a pigeon, more or less. It might be a duck. You're starting to like it.",
            "mild_failure": "The pigeon has three legs. Dez says that's 'his signature'.",
            "failure": "The pigeon wriggles off your shoulder overnight and is now on your forehead.",
            "critical_failure": "The pigeon flies away completely, leaving a pigeon-shaped bald patch and a very sore arm.",
            "checks": {"health": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S", "money": "-S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
        },
        {
            "label": "Ask for something cooler",
            "description": "A dragon. A skull. A dragon eating a skull.",
            "critical_success": "Dez is impressed. It's the best dragon in the county, and it occasionally breathes a small, warm puff of smoke.",
            "success": "A fierce little dragon. Dez is sulking, but it looks great.",
            "mild_success": "Dez does a dragon, but it's clearly a pigeon trying to look like a dragon.",
            "mild_failure": "Dez does the skull, then gives it a pigeon's beak just to annoy you.",
            "failure": "It reads 'DRAOGN'. Dez says it's an old Welsh spelling.",
            "critical_failure": "The dragon wakes up, sets fire to the shed, and Dez blames you on the local news.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "money": "-S"},
            "failure_effects": {"health": -20, "happiness": "-S"},
        },
        {
            "label": "Just draw it on with a pen",
            "key": "draw_it_on_in_biro_instead",
            "description": "Nothing that lasts. Just ink.",
            "critical_success": "Your pen pigeon is so convincing that Dez offers you a job.",
            "success": "It looks great for three days, and then you get a free new one.",
            "mild_success": "It smudges, but people say it's 'very artistic'.",
            "mild_failure": "It comes off on your bedsheets. Your mum thinks you've been bitten by something.",
            "failure": "Your art teacher sees it, gives you a C and tells every other teacher. All your school marks suffer.",
            "critical_failure": "You use permanent marker by mistake. Your pigeon will be with you until spring.",
            "text_variants": [
                {
                    "conditions": {"age": {"min": 18}},
                    "failure": "Your old art teacher spots it at the bus stop, gives it a C and writes to everyone who ever gave you a certificate. Your qualifications suffer.",
                }
            ],
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"social": "-XS", "academics": "-L"},
        },
        {
            "label": "Walk away from Dez",
            "description": "Back away slowly. Don't make eye contact with the blinking one.",
            "critical_success": "You walk away and feel a tremendous sense of wisdom. Later you learn Dez's shed was condemned the next week.",
            "success": "You go home with clean, ordinary skin and a funny story.",
            "mild_success": "You leave, though Dez shouts 'You'll be back' and you have a feeling he might be right.",
            "mild_failure": "Dez follows you halfway down the road, describing pigeons.",
            "failure": "Everyone you know hears you were too scared. They start calling you 'Pigeon', which is funny, considering.",
            "critical_failure": "You trip over his garden gnome on the way out and get a gnome-shaped bruise, which is basically a tattoo.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
