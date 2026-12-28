# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   travel_goat_takes_charge [travel_mishaps/goat_business.py]: hire_the_goat_as_a_guide on a win (in 8 to 20 days), if its conditions hold
# --- End of story links ---

# The Gap Year Goat

EVENT = {
    "id": "travel_gap_year_goat",
    "title": "The Goat Has Your Passport",
    "description": (
        "Your gap year is going well until a goat at a mountain hostel eats "
        "your passport. Then it eats your backpack. Then it gets on the "
        "next bus out of town, wearing your sunglasses.\n\n"
        "The hostel owner shrugs and says the goat does this every summer."
    ),
    "stages": ["young_adult"],
    "options": [
        {
            "label": "Chase the bus",
            "description": "Run! The goat has your whole life.",
            "critical_success": "You catch the bus, find the goat and somehow get your passport back in one piece. The goat buys you a coffee by way of apology.",
            "success": "You catch up at the next stop and get your backpack back. The passport's a bit chewed but works.",
            "mild_success": "You get your sunglasses back. The goat keeps the passport, but you get a nice photo with it.",
            "mild_failure": "You run five miles and the goat waves at you from the back window.",
            "failure": "You collapse halfway up a mountain. A farmer gives you a lift back to the hostel on a donkey.",
            "critical_failure": "You chase the bus off a mountain path and roll halfway down the hill.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"health": "-L"},
            "deadly": "Chased a goat with their passport off the side of a mountain",
        },
        {
            "label": "Go to the embassy",
            "description": "Forms. Queues. Hope.",
            "critical_success": "The embassy staff are so moved by your goat story that they give you a new passport and a cup of tea, and send you home first class.",
            "success": "A new passport in two days. The man at the desk says this happens more than you'd think.",
            "mild_success": "A temporary passport. It has a picture of you looking very tired.",
            "mild_failure": "The embassy is closed for a week. You sleep in the hostel's hammock.",
            "failure": "The embassy refuses to believe a goat ate your passport. You have to fill in a form called 'Animal Incident (Other)'.",
            "critical_failure": "The goat is in the embassy queue ahead of you, using your passport. They believe it, not you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "intelligence": "+S", "money": "-S"},
        },
        {
            "label": "Stay and become a local",
            "description": "You didn't need to go home anyway.",
            "critical_success": "You settle in for the season, learn the language and run a little café on the mountain. The goat is your best customer, and sees you off at the bus.",
            "success": "A wonderful few weeks working at the hostel. You learn to cook, make friends and find yourself.",
            "mild_success": "You stay, but mostly you just wash dishes. It's peaceful, though.",
            "mild_failure": "Everyone in town calls you 'the one the goat robbed'. It sticks.",
            "failure": "Your mum finds out and is absolutely furious. She calls every day.",
            "critical_failure": "The goat comes back and gets your job at the hostel. It's better at it than you.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
        {
            "label": "Hire the goat as a guide",
            "description": "It clearly knows its way around.",
            "critical_success": "The goat leads you on the trip of a lifetime: secret waterfalls, hidden villages, and finally to your passport, safe in a cave. The goat follows you home.",
            "success": "The goat is an excellent guide. You see things no tourist has ever seen, and the goat follows you home.",
            "mild_success": "The goat mostly leads you to fields of tasty grass, but the views are amazing. It follows you home anyway.",
            "mild_failure": "The goat walks you in circles and eats your map.",
            "failure": "The goat abandons you on a mountain at sunset. You find your way back at dawn.",
            "critical_failure": "The goat leads you to a cliff, looks at you meaningfully and leaves.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "sets": {"pets": "+1"},
        },
    ],
}
