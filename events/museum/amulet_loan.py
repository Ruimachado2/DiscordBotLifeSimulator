# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_mus_amulet_loan [museum/after_mus_amulet_loan.py]: wear_it_all_day on a loss (in 2 to 8 days)
#   after_mus_amulet_loan_well [museum/after_mus_amulet_loan_well.py]: wear_it_all_day on a win (in 2 to 8 days)
# --- End of story links ---

# The Lucky Tooth

EVENT = {
    "id": "mus_amulet_loan",
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Lucky Tooth",
    "description": "The museum lends out some old things that people may touch and borrow. One of them is a large yellow tooth on a string, with a label saying LUCKY (UNVERIFIED), which means nobody has checked.",
    "options": [
        {
            "label": "Wear it all day",
            "description": "Verify it yourself.",
            "critical_success": "Every light goes green and there are coins down every cushion. You return it with real reluctance.",
            "success": "A pleasingly lucky day: you find a coin and a parking space you didn't need.",
            "mild_success": "Mildly lucky. Your toast lands on its side.",
            "mild_failure": "A goose takes a strong interest in the string.",
            "failure": "The luck runs backwards. You step in three separate things.",
            "critical_failure": "A goose takes the tooth, and your dignity, across the high street in front of everyone.",
            "effects": {
                "happiness": "+M",
            },
            "money_gained": {
                "success": "+XS",
                "critical_success": "+S",
            },
            "text_variants": [
                {
                    "conditions": {"flags": ["item_phoenix_amulet"]},
                    "success": "The Phoenix Amulet tolerates the company. You find a coin and a parking space.",
                    "failure": "The tooth and the Phoenix Amulet don't get on. You spend the day untangling them and stepping in things.",
                }
            ],
        },
        {
            "label": "Investigate it",
            "description": "Science first.",
            "critical_success": "It's the tooth of something nobody has named. A university sends a very excited letter.",
            "success": "It's a horse tooth. You write a tidy little label and they use it.",
            "mild_success": "Probably a horse. Possibly a big uncle.",
            "mild_failure": "You drop it down the back of a radiator for an hour.",
            "failure": "You chip it with a ruler. There is a form.",
            "critical_failure": "You poke the tooth. It bites, and then it swallows, which nobody thought a single tooth could do. The handling desk adds a line to the label about you.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "health": "-XS",
            },
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "All that studying, and you know a horse tooth on sight. You write the label with your letters after your name.",
                    "mild_failure": "You start to study it properly and drop it down the back of a radiator for an hour.",
                }
            ],
            "deadly": "Bitten by a museum exhibit",
        },
        {
            "label": "Put it back politely",
            "description": "You don't need luck.",
            "critical_success": "The woman at the desk says nobody ever puts it back nicely, and hands you a sticker and a sweet.",
            "success": "You return to your day, luck unaltered.",
            "mild_success": "You put it back. It's still warm, and that bothers you.",
            "mild_failure": "You put it back in the wrong drawer and have to explain.",
            "failure": "The string tangles in your cuff and you set off the door alarm.",
            "critical_failure": "You put it back. It's in your pocket at teatime, and you're accused of theft.",
            "effects": {
                "stress": "-S",
            },
            "difficulty": "easy",
        },
    ],
}
