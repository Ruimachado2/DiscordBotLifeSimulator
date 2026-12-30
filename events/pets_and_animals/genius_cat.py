# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_pet_genius_cat [pets_and_animals/after_pet_genius_cat.py]: put_it_to_work on a loss (in 2 to 8 days)
#   after_pet_genius_cat_well [pets_and_animals/after_pet_genius_cat_well.py]: put_it_to_work on a win (in 2 to 8 days)
# --- End of story links ---

# The Cat Has Opinions

EVENT = {
    "id": "pet_genius_cat",
    "title": "The Cat Has Opinions",
    "description": (
        "You come home to find a cat sitting at your laptop. It has let itself "
        "in, and its collar says Professor Biscuits. It has finished your tax "
        "return, corrected three of your emails and left a sticky note that "
        'just says "Do better."\n\n'
        "It is now looking at you the way a teacher looks at a student who "
        "has eaten the glue."
    ),
    "options": [
        {
            "label": "Ask it for life advice",
            "description": "It clearly knows things.",
            "critical_success": "Professor Biscuits produces a ten-year plan, a reading list and a skincare routine. You follow it all. You're thriving, and the cat takes full credit.",
            "success": "Professor Biscuits draws you a flowchart in the litter tray. It is the most useful document you have ever seen. Your life improves overnight.",
            "mild_success": "The cat writes you some advice, but half of it is in a language only cats understand. The half you can read is excellent.",
            "mild_failure": "The cat listens, then gives you one slow blink. You spend a week trying to work out what it meant and feel only slightly wiser.",
            "failure": "The cat listens to your problems, sighs heavily, and knocks your phone off the table. Somehow you feel worse than if it had actually said something.",
            "critical_failure": "The cat's advice is to sleep in a sunbeam and ignore everyone. You try it for a day and lose your keys, your phone and most of your dignity.",
            "checks": {"intelligence": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"intelligence": "+L", "happiness": "+S"},
        },
        {
            "label": "Put it to work",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_cat_four_names",
                            }
                        ],
                    },
                    "success": "You set up Professor Biscuits as a freelance accountant. The ginger visitor with four names applies for a job, under all four.",
                    "failure": "The cat starts its own firm with the ginger one with four names, who is very hard to sue.",
                },
            ],
            "description": "That brain could pay the rent.",
            "critical_success": "Professor Biscuits lands a huge client and makes partner. The firm is renamed 'Biscuits and You', in that order, and the tuna flows freely.",
            "success": "You set the cat up as a freelance accountant. Clients love it. It insists on being paid in tuna, and frankly so do you.",
            "mild_success": "Clients love the cat, but the cat keeps 70 percent of the fees for 'expertise'. You get the rest and a few complimentary hairballs.",
            "mild_failure": "The cat does the books for one client, then naps for three weeks. That client is happy. The other nine are threatening to leave.",
            "failure": "The cat starts its own firm, poaches every client in town and sends you an invoice for 'emotional labour'.",
            "critical_failure": "The cat audits YOU and reports you to the tax office. You spend a month explaining that your accountant is a cat. Only the cat believes you.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "+S", "social": "+S"},
        },
        {
            "label": "Reassert dominance",
            "description": "You pay for the food here.",
            "critical_success": "You stand tall and the cat stands down. It brings you your slippers, hands back the laptop and even lets you sit in your own chair.",
            "success": "You stand tall and declare yourself head of the household. The cat blinks slowly. It is willing to let you believe this. For now.",
            "mild_success": "The cat agrees you're in charge of the house, but not the sofa, the bed or the sunny bit of the kitchen. You'll take it.",
            "mild_failure": "The cat lets you finish your speech, then sits on the exact page you were reading. You both know who won.",
            "failure": "The cat calmly changes the Wi-Fi password. You do not know the new one. Nobody knows the new one. Except the cat.",
            "critical_failure": "The cat locks you out and orders itself a sushi platter on your account. You watch it eat through the window, slowly, with eye contact.",
            "checks": {"happiness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Enrol yourself in its classes",
            "description": "If you can't beat it, learn from it.",
            "critical_success": "You graduate with honours, a dead-mouse diploma and a mortarboard made from a cereal box. The cat even purrs at the ceremony. Once.",
            "success": "Night school with Professor Biscuits is tough but fair. You graduate top of a class of one. The cat gives you a dead mouse as a diploma.",
            "mild_success": "You pass, but only just. The cat marks your final paper with a single paw print and one small, disappointed hair.",
            "mild_failure": "You make it to week three before the cat expels you for insufficient napping. You did learn where all the warm spots are.",
            "failure": "You fail the entrance exam. The exam was a single cardboard box. You still don't know what the right answer was.",
            "critical_failure": "You fail so badly the cat enrols you in remedial classes taught by the goldfish next door. The goldfish is also disappointed.",
            "conditions": {"intelligence": {"min": 40}},
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L", "stress": "-S"},
        },
    ],
}
