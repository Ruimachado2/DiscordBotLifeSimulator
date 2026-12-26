# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   time_fiver_manager [time_travel/fiver_manager.py]: take_it_to_the_bank on a win (in 6 to 15 days)
# --- End of story links ---

# A banknote from the future turns up in your coat

EVENT = {
    "id": "time_future_fiver",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Fiver, Slightly Ahead of Schedule",
    "description": (
        "You find a five-pound note in your old coat pocket. It's the right size and "
        "the right colour, but the Queen... the portrait... is of somebody you've "
        "never seen. There's a date in the corner, a long way off, and a small "
        "hologram of a sandwich.\n\n"
        "It feels very much like real money. That's the worrying part."
    ),
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["time_traveller"]},
                    "success": "You know better than to ask what year it's from. The till beeps, and you walk out with crisps and four pounds in change.",
                    "failure": "The shopkeeper says you're the third time traveller this week and he's had enough of their fivers.",
                }
            ],
            "label": "Spend it at the corner shop",
            "description": "Cash is cash.",
            "critical_success": "The shopkeeper takes it without blinking, says 'ah, one of these', and gives you full change. It's the best bag of crisps you've ever eaten.",
            "success": "The till accepts it with a cheerful beep. You walk out with crisps, a drink and four pounds in change.",
            "mild_success": "The shopkeeper squints but takes it. You get a bag of sweets and a strange look.",
            "mild_failure": "The shopkeeper holds it up to the light, then says 'next year, love'. You leave with nothing and a faint feeling of failure.",
            "failure": "The till makes a sad noise. The shopkeeper says it's 'play money, and not even good play money'.",
            "critical_failure": "The till eats the note. It prints a receipt for 'one future, unredeemed' and you leave without your crisps or your dignity.",
            "checks": {"social": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} asks who's in the portrait. You make up a story, and now {partner} tells it better than you do.",
                    "failure": "The frame warms up at six every evening. {partner} has started drying socks on it.",
                }
            ],
            "label": "Frame it and hang it on the wall",
            "description": "A conversation piece. A very worrying one.",
            "critical_success": "Visitors adore it. One says it's the most interesting thing they've ever seen in a hallway, and a gallery asks about it. You say no, but you feel flattered.",
            "success": "It looks great above the radiator and guests ask about it. You make up a story each time, and each one is better.",
            "mild_success": "It hangs rather crookedly, but it makes a good talking point.",
            "mild_failure": "The hologram sandwich flickers all night. You sleep badly and dream about lunch.",
            "failure": "The frame warms up every evening at six o'clock. You take it down but you can still hear a faint ticking.",
            "critical_failure": "By morning the note has aged forty years, and the date has gone from the future to 'last Tuesday'. The frame is empty by lunchtime.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Take it to the bank",
            "description": "Ask a professional.",
            "critical_success": "The cashier says 'we've been expecting you', gives you a small bonus and a free pen, and doesn't ask a single question. You feel quite special.",
            "success": "The cashier pays you out in actual pounds, and a manager smiles at you from the back in a way that is a bit odd.",
            "mild_success": "The bank accepts it, after a phone call to someone called 'Head Office, Later'.",
            "mild_failure": "The cashier says she'll 'have to ask someone', and goes away for forty minutes. She doesn't come back, and a different cashier gives you a leaflet.",
            "failure": "The bank refuses it, and the manager says it's 'a bit early' for that note. You're not sure what that means.",
            "critical_failure": "The bank keeps the note, takes your name, and gives you an appointment 'in the near future'. It's a very long queue.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "stress": "+XS"},
        },
        {
            "label": "Put it back in the coat",
            "description": "Don't tempt fate.",
            "critical_success": "You put it back, and next week there's a ten in the other pocket. Fate has a sense of humour, and it likes you.",
            "success": "You forget about it entirely, and feel a lot calmer for having done so.",
            "mild_success": "You put it away and try not to think about it. You think about it a bit.",
            "mild_failure": "You keep checking that it's still there. It is. Each time, the hologram sandwich looks a little more smug.",
            "failure": "The coat starts to hum faintly. You leave it at the back of the wardrobe and don't wear it for a month.",
            "critical_failure": "You find another fiver in the coat tomorrow, then another, each from a stranger date. By Friday you are very nervous in the lift.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "money_gained": {"critical_failure": "+S", "critical_success": 10},
        },
    ],
}
