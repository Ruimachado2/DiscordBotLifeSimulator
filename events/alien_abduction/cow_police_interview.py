# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_returned_cow [alien_abduction/returned_cow.py]: return_her_to_the_farmer on extreme failure (next day)
# --- End of story links ---

# Follows "Return her to the farmer" in returned_cow.py, on a natural 1.

EVENT = {
    "id": "alien_cow_police_interview",
    "title": "Helping the Police With Their Enquiries",
    "description": (
        "Two officers are at the door with a notebook and a very patient look. "
        "The farmer has reported a stolen cow. You're now the main suspect.\n\n"
        "'We just need you to explain,' says the younger one, 'how you came to have Daisy.'"
    ),
    "after": {
        "event": "alien_returned_cow",
        "option": "return_her_to_the_farmer",
        "outcome": "critical_failure",
        "in_days": 1,
    },
    "options": [
        {
            "label": "Tell the truth: she fell out of the sky",
            "conduct": "honest",
            "description": "Honesty is the best policy. Usually.",
            "critical_success": "The older officer goes quiet, then admits he saw a ring of lights over the farm in 1998. The case is closed, and you get a cup of tea and a very firm handshake.",
            "success": "They write 'cow fell from sky' in the notebook, look at it for a long time, then write 'nothing more to do'.",
            "mild_success": "They don't believe a word, but the sky-shaped hole in the farmer's story helps. You're let off with a warning about wasting police time.",
            "mild_failure": "They ask if you've been drinking. You haven't. They ask again, more slowly.",
            "failure": "They take you to the station 'to help you remember'. You tell the story four more times. It doesn't improve.",
            "critical_failure": "They send a nice lady with a clipboard to talk to you about your 'recent stress'. She stays for three hours and writes a lot.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Say you found her wandering in a field",
            "description": "It's almost true. She did land in a garden.",
            "critical_success": "It belongs to whoever finds it, apparently. The officers thank you for helping and Daisy is officially yours.",
            "success": "They accept it, tell the farmer to mend his fences and go home.",
            "mild_success": "They accept it, but make you fill in a form about every field you've ever been in.",
            "mild_failure": "Daisy, listening, moos 'sky' very clearly in English. You pretend not to hear.",
            "failure": "There's no field. They've checked. There's a crater in your lawn, though.",
            "critical_failure": "You are charged with 'having a cow in strange circumstances', which is somehow a real crime.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+L", "money": "-S"},
            "critical_success_sets": {"pets": "+1"},
        },
        {
            "label": "Take them to see Daisy",
            "description": "Let the cow speak for herself.",
            "critical_success": "Daisy takes one look at the officers, burps up a glowing, perfect rose, and walks into the police van. The case is dropped, and nobody mentions it again.",
            "success": "Daisy's tiny silver medal, her hospital pictures and her habit of staring at the sky are enough to convince them she's not from round here.",
            "mild_success": "They find the silver medal fascinating, take photos and leave looking a bit pale.",
            "mild_failure": "Daisy refuses to look at anyone and eats an officer's hat.",
            "failure": "Daisy kicks the younger officer into a hedge. That's another statement to write.",
            "critical_failure": "Daisy says one word in English to the sergeant. It's his own first name. He's not sure he wants you charged any more, but he wants you far away from him.",
            "checks": {"health": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "health": -15},
        },
        {
            "label": "Say nothing without a lawyer",
            "key": "say_nothing_without_a_solicitor",
            "description": "It's your right. It's also very slow.",
            "critical_success": "Your lawyer turns out to be an old friend of the police chief and by lunchtime it's all been forgotten.",
            "success": "After two hours of 'no comment' the officers get bored and leave. The farmer drops it.",
            "mild_success": "It takes all day, but they let you go with a warning.",
            "mild_failure": "Your lawyer arrives late. And in a pirate costume. It was a long weekend.",
            "failure": "The lawyer's bill is bigger than the cow.",
            "critical_failure": "You say 'no comment' to everything, including 'is your name your name'. It does not help.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": 20, "money": "-M"},
        },
    ],
}
