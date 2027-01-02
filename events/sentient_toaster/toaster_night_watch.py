# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   toaster_burglar_apprentice [sentient_toaster/burglar_apprentice.py]: make_the_burglar_breakfast on a big win (in 6 to 15 days), if its conditions hold
# --- End of story links ---

# Crumbles on Night Watch
# Drawn while Crumbles is your pet: it catches a burglar.

EVENT = {
    "id": "toaster_night_watch",
    "once": True,
    "conditions": {"flags": ["pet_toaster"], "pets": {"min": 1}},
    "title": "Crumbles on Night Watch",
    "description": (
        "At 2 a.m. you're woken by a loud POP from the kitchen. You creep "
        "downstairs to find a burglar pinned against the fridge by a hail "
        "of hot crumpets.\n\n"
        'Crumbles glows a fierce orange. "I have apprehended the intruder," '
        'it says. "Awaiting further instructions."'
    ),
    "options": [
        {
            "label": "Call the police",
            "description": "Let the professionals take it from here.",
            "critical_success": "The burglar turns out to be a wanted jewel thief. You and Crumbles get a big reward, a medal and your photo in the paper. Crumbles has it framed.",
            "success": "The police arrive, impressed. The burglar is taken away covered in butter. You get a thank-you letter and a small reward.",
            "mild_success": "The police come, eventually. They spend more time taking selfies with Crumbles than doing paperwork, but the burglar is caught.",
            "mild_failure": "While you're on the phone, the burglar slips out the back. Crumbles feels it has failed you and won't toast for a day.",
            "failure": "The police arrive and arrest the wrong person: you, holding a smoking toaster. It takes all night to explain.",
            "critical_failure": "The burglar escapes with your telly while the police argue about whether a toaster can be a witness. It can't, apparently.",
            "money_lost": {"critical_failure": -200},
            "checks": {"social": 1},
            "critical_success_effects": {"money": 500},
            "effects": {"money": "+M", "stress": "-S"},
            "critical_failure_effects": {"happiness": -20},
        },
        {
            "label": "Let Crumbles interrogate them",
            "description": "Good toaster, bad toaster.",
            "critical_success": "Crumbles gets the truth out of the burglar in minutes. They confess to forty burglaries, return everything they've ever stolen and become a baker instead.",
            "success": "Crumbles' stare is too much. The burglar apologises, gives back a neighbour's stolen bike and leaves a fiver for the crumpets.",
            "mild_success": "The burglar confesses, mostly to stop Crumbles' terrible bread puns. It's a win, sort of.",
            "mild_failure": "Crumbles and the burglar end up chatting about their childhoods. By sunrise they're friends. The burglar takes a crumpet and leaves.",
            "failure": "Crumbles asks so many questions that the burglar escapes while it's still on 'What is your favourite jam?'",
            "critical_failure": "The burglar talks Crumbles into a heist. You find them both missing in the morning. Crumbles comes back at noon looking guilty and covered in jam.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+M"},
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Make the burglar breakfast",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "toaster_moves_in",
                                "option": "make_it_head_chef",
                            },
                        ],
                    },
                    "success": "Your head chef cooks its best meal ever. The burglar cries into the warm butter and promises to stop stealing.",
                    "critical_success": "It's the head chef's finest work. The burglar asks you to be their reference.",
                },
            ],
            "description": "Maybe they just need a good meal.",
            "critical_success": "Over tea and toast, the burglar breaks down and tells you their story. They turn their life round, and every Christmas you get a card and a cake.",
            "success": "The burglar is so touched by Crumbles' toast that they promise to stop stealing. You feel like a good person.",
            "mild_success": "The burglar eats everything, says thanks and leaves. They don't steal anything. They do take the butter.",
            "mild_failure": "The burglar eats your breakfast, then takes your lunch for later. Crumbles is appalled.",
            "failure": "The burglar eats, says 'cheers', then steals your wallet on the way out. Crumbles fires a crust after them, too late.",
            "critical_failure": "The burglar comes back the next night with friends, expecting breakfast. And the night after. You're running a café now.",
            "checks": {"social": 1, "stress": -1},
            "money_lost": {"failure": "-S"},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Go back to bed",
            "description": "Crumbles has it handled.",
            "critical_success": "You wake to find the burglar has been handed to the police, the kitchen tidied and a fresh breakfast waiting. Crumbles salutes you.",
            "success": "In the morning, the burglar is gone and so is the problem. Crumbles just says 'Sorted.' You don't ask.",
            "mild_success": "You sleep well. Crumbles kept watch all night and is very tired. It makes the toast very slowly.",
            "mild_failure": "You can't sleep for the sound of Crumbles lecturing the burglar about 'respecting other people's crumbs'.",
            "failure": "The burglar talks their way past Crumbles and takes your bike. Crumbles is embarrassed for days.",
            "critical_failure": "You wake to find the burglar asleep on your sofa and Crumbles making them pancakes. They've moved in.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
