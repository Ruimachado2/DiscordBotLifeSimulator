# The Petition for Better Weather

EVENT = {
    "id": "net_weather_petition",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Petition for Better Weather",
    "description": (
        "On a wet Tuesday you started an online petition to 'ask the sky to try harder'. You expected "
        "four signatures. It has forty thousand.\n\n"
        "The council has replied with a very serious statement. A newspaper wants to interview you. "
        "A man has signed it 900 times, each time as a different cloud."
    ),
    "options": [
        {
            "label": "Take it seriously",
            "description": "Write a formal reply to the sky.",
            "critical_success": "Your letter to the sky is so earnest that the next day is sunny. The papers call you a 'weather whisperer' and a small mug company asks for a design.",
            "success": "Your letter is read out on local radio and it brightens up by Friday. Coincidence, but it counts.",
            "mild_success": "It stays drizzly, but people thank you for trying. Your letter gets a nice frame at the library.",
            "mild_failure": "The weather gets worse, and a few signers blame you personally.",
            "failure": "The sky replies with a thunderstorm. Your letter gets soaked and the ink runs all over the carpet.",
            "critical_failure": "Heavy rain begins the minute you hit send, and the reporters hold you responsible for the entire month.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Sell umbrellas",
            "description": "Rain is good for business.",
            "critical_success": "Your 'Petitioner's Umbrella' sells out in two days. You now hold the national record for most umbrellas sold per cloud.",
            "success": "You sell a few hundred umbrellas with the slogan 'I signed'. The profit is comfortable.",
            "mild_success": "You sell a modest number, mostly to people who already own one.",
            "mild_failure": "The umbrellas are shipped late and the sun comes out. Returns are huge.",
            "failure": "You order too many and the box is full of the wrong colour. You pay for storage.",
            "critical_failure": "A gust takes the whole stock into the canal. Insurance does not cover 'rain-related irony'.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Hand it over to the council",
            "description": "Let someone official deal with the sky.",
            "critical_success": "The council forms a Sky Committee and makes you honorary chair. Biscuits are provided.",
            "success": "The council accepts the petition with a formal frown. The relief lasts a week.",
            "mild_success": "They promise to 'look into it', which is the same as doing nothing but with more paperwork.",
            "mild_failure": "The council loses the petition and starts a new one asking for its return.",
            "failure": "They send you a form for the petition, to be filled in by the petition.",
            "critical_failure": "The council invoices you for 'weather-related administration'. The sum is oddly precise.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"money": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You hand it to yourself, in your capacity as councillor, and accept it with a formal frown. It's the best meeting you've ever had.",
                    "failure": "As a councillor you are obliged to send yourself a form for the petition. You do. You reject it.",
                    "mild_success": "The council, which is partly you, agrees to 'note' the sky.",
                },
            ],
        },
        {
            "label": "Delete it",
            "description": "It has gone too far.",
            "critical_success": "You delete it and nobody notices. By evening the sun is out and you feel like a genius.",
            "success": "The petition vanishes quietly and people forget. You get your Tuesday back.",
            "mild_success": "A few forty-thousand-strong grumbles follow, but they pass.",
            "mild_failure": "The cloud man starts a new one, called 'Bring Back the Petition'.",
            "failure": "Forty thousand people are cross at you and say so, kindly, in all caps.",
            "critical_failure": "Deleting it breaks the page and the petition reopens with the title in Latin. It gets worse.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Ask the Llama people to hum for sun",
            "description": "They owe you a favour.",
            "conditions": {"rep": {"cult": {"min": 2}}},
            "critical_success": "Thirty beige robes hum on your lawn and the sun comes out for a week. The paper credits you, and so does an ice cream company.",
            "success": "The humming goes well. It brightens up by teatime.",
            "mild_success": "It stops raining on your house only.",
            "mild_failure": "They hum for rain by mistake.",
            "failure": "The neighbours complain about the humming, and it's still wet.",
            "critical_failure": "A very small thundercloud follows you home.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"cult": "+1"}},
        },
    ],
}
