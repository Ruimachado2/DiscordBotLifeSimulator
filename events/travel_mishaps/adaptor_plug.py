# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_travel_adaptor_plug [travel_mishaps/after_travel_adaptor_plug.py]: borrow_someone_else_s_charger on a loss (in 2 to 8 days)
#   after_travel_adaptor_plug_well [travel_mishaps/after_travel_adaptor_plug_well.py]: borrow_someone_else_s_charger on a win (in 2 to 8 days)
# --- End of story links ---

# The Wrong Adaptor

EVENT = {
    "id": "travel_adaptor_plug",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Wrong Adaptor",
    "description": (
        "Your phone is at two per cent. The hotel room has one socket, and it is exactly the wrong shape. The adaptor in your bag fits every plug on earth except this one.\n\n"
        "Reception is closed. The vending machine is out of order. You are very, very tired."
    ),
    "options": [
        {
            "label": "Wedge it in with a toothbrush",
            "description": "A small, brave act of engineering.",
            "critical_success": "The plug sits snugly, the phone charges, and you feel like a genius. A passing electrician on the landing applauds.",
            "success": "It works. The phone beeps and you sleep well, feeling very clever.",
            "mild_success": "It charges slowly, and only if you hold your breath.",
            "mild_failure": "The plug falls out every ten minutes. You get a total of five per cent.",
            "failure": "There is a spark and a smell. The room goes dark and you are very sorry.",
            "critical_failure": "The whole floor loses power. You hide in the bathroom while the night manager walks round checking.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "text_variants": [
                {
                    "conditions": {"flags": ["mood_electrified"]},
                    "success": "You are still faintly charged from before. You hold the phone for ten minutes and it reaches eighty per cent.",
                    "failure": "There is a spark, mostly from you. The whole hotel goes dark.",
                }
            ],
        },
        {
            "label": "Borrow someone else's charger",
            "description": "Knock on a stranger's door.",
            "critical_success": "The stranger in room 14 lends you a charger and a biscuit. You are friends for life, or at least until breakfast.",
            "success": "A kind neighbour lends you a charger. You promise to return it and do.",
            "mild_success": "They only have a slow charger, but it is better than nothing.",
            "mild_failure": "The stranger is asleep and furious. You tiptoe away, empty-handed.",
            "failure": "You knock on the wrong door. The man answers in a towel and a shower cap.",
            "critical_failure": "The door opens onto a wedding after-party. You are given a drink and a seat and miss your morning.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Go to bed and trust fate",
            "description": "It is only a phone. Nothing goes wrong without one.",
            "critical_success": "You sleep deeply, wake naturally, and the morning is clear and calm. It turns out you did not need the alarm at all.",
            "success": "You sleep well. The phone is dead, and so is the stress.",
            "mild_success": "You sleep, wake up late and rush a bit, but it is fine.",
            "mild_failure": "The alarm does not go off. You oversleep and miss breakfast.",
            "failure": "The alarm does not go off. You miss the coach and have to take a taxi.",
            "critical_failure": "You miss the coach, the taxi, and the second coach. A stranger gives you a lift in a van of ducks.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+XS"},
            "failure_effects": {"money": "-S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "A seasoned traveller sleeps through anything. The phone is dead, and so is the stress.",
                    "failure": "Old hands don't need alarms, you told yourself. You miss the coach and take a taxi.",
                }
            ],
        },
        {
            "label": "Charge it in the lobby",
            "description": "A public socket, and time to feel sorry for yourself.",
            "critical_success": "The lobby has a friendly night porter, a sofa and a charger that fits. You chat for an hour.",
            "success": "A lobby socket works. The phone comes back to life as you sip a free tea.",
            "mild_success": "The lobby socket works, but you have to sit by the potted plant.",
            "mild_failure": "The socket works until the cleaner unplugs it for the hoover.",
            "failure": "The porter tells you the lobby is for guests only, and you are a guest, but he does not believe you.",
            "critical_failure": "You fall asleep on the sofa and wake up with the phone stolen. It had two per cent left, and the new one costs a great deal more than that.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"money": "-XS"},
            "critical_failure_effects": {"money": -220},
        },
    ],
}
