# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_poltergeist_flatmate [supernatural/after_super_poltergeist_flatmate.py]: buy_it_its_own_milk on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Flatmate Nobody Can See

EVENT = {
    "id": "super_poltergeist_flatmate",
    "stages": ["young_adult", "adult"],
    "conditions": {"living": "shared"},
    "title": "The Flatmate Nobody Can See",
    "description": 'Your shared house has a poltergeist. It slams doors, eats the yoghurts with your name on, and has just left a note on the fridge in spidery writing:\n\n"I HAVE LIVED HERE SINCE 1952. I WOULD LIKE TO BE ON THE RENT AGREEMENT. ALSO WE ARE OUT OF MILK."',
    "options": [
        {
            "label": "Put it on the chores rota",
            "description": "Everyone pulls their weight, alive or not.",
            "critical_success": "The poltergeist is the best flatmate you've ever had. The bathroom sparkles and the bins go out by themselves.",
            "success": "It takes the hoovering very seriously. Things fly about a bit, but the carpet has never been cleaner.",
            "mild_success": "It does the washing-up, but only by throwing every plate at the ceiling first. Most of them come down clean.",
            "mild_failure": "It agrees to the rota, then does all its chores at 3 a.m., loudly, with a saucepan.",
            "failure": "It rearranges the rota so you're on toilets forever. In blood. Well, ketchup. Probably ketchup.",
            "critical_failure": "It takes over the rota entirely and puts the living flatmates on it in shifts. You now dust the attic at midnight.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Charge it rent",
            "description": "It's only fair.",
            "critical_success": "It pays in old pennies, which turn out to be wildly rare. The whole house goes out for dinner on the ghost.",
            "success": "It pays in buttons and a 1950s ten-shilling note. A coin shop gives you a decent sum for the note.",
            "mild_success": "It pays in buttons. Lots of buttons. You can sell some of them, in theory.",
            "mild_failure": "It pays in buttons, then takes them back in the night. You hear it counting them.",
            "failure": "It refuses and starts charging YOU rent. Your wallet is lighter every morning.",
            "critical_failure": "It hires a ghost solicitor. You now owe seventy years of back rent to a man in a top hat who lives in the airing cupboard.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Hold a house meeting",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["demon_haunting"],
                    },
                    "success": "Pib chairs the meeting. The poltergeist is so keen to get away from him that it agrees to everything.",
                    "failure": "Pib and the poltergeist team up and vote together. You lose every vote, including the one about your own bedroom.",
                },
            ],
            "description": "Agenda item one: the yoghurts.",
            "critical_success": "The meeting is a triumph. The poltergeist apologises for the yoghurts and bakes a cake. It's a bit cold in the middle, but so is it.",
            "success": "You talk it out. It agrees to knock before slamming doors, which is basically the same, but polite.",
            "mild_success": "The meeting goes well until someone mentions the milk, and the kettle flies across the room in protest.",
            "mild_failure": "The poltergeist takes the minutes, then hides them. Nobody remembers what was agreed.",
            "failure": "The meeting turns into a shouting match with a cupboard. The cupboard wins.",
            "critical_failure": "The poltergeist calls a vote and wins it by adding lots of fake votes. You're moved into the smallest room.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-S"},
        },
        {
            "label": "Buy it its own milk",
            "description": "A peace offering. Semi-skimmed.",
            "critical_success": "The poltergeist is so touched it never takes your food again and leaves a pint on your doorstep every morning.",
            "success": "It's delighted. The slamming stops and you get your yoghurts back, mostly.",
            "mild_success": "It drinks the milk and seems calmer, though it still rattles the cutlery at night.",
            "mild_failure": "It wanted full-fat. The milk is poured into your shoes.",
            "failure": "It doesn't drink milk, it's a ghost. It's insulted. The doors slam for a week.",
            "critical_failure": "It turns all the milk in the house sour, then the cheese, then somehow the bread.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M", "happiness": "+S", "money": "-XS"},
        },
    ],
}
