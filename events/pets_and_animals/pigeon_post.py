# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_pigeon_spoons [pets_and_animals/pigeon_spoons.py]: write_back on mild success or high success (in 5 to 14 days)
# --- End of story links ---

# The Pigeon Post

EVENT = {
    "id": "pet_pigeon_post",
    "title": "Letter by Pigeon",
    "description": (
        "A pigeon has started turning up at your window every morning with "
        "a tiny letter tied to its leg. The letters are addressed to you, "
        "but you don't know who sends them. Today's says 'They know about "
        "the spoons. Act now.'\n\n"
        "You don't know anything about any spoons."
    ),
    "stages": ["young_adult", "adult"],
    "options": [
        {
            "label": "Write back",
            "description": "Ask politely who they are and what spoons.",
            "critical_success": "Your letter friend turns out to be an old spy who gives you a small fortune for 'keeping the spoons safe'. You still don't know what spoons.",
            "success": "You start writing to each other. Your new friend is funny and kind, and sends you a recipe for scones.",
            "mild_success": "The reply is friendly but very mysterious. At least the pigeon seems happy.",
            "mild_failure": "The reply just says 'wrong answer' and the pigeon gives you a disappointed coo.",
            "failure": "Your reply gets you added to a mysterious list. People in long coats start following you.",
            "critical_failure": "Your letter reaches the wrong people. Three men in sunglasses search your kitchen and take all your spoons.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "money_lost": {"critical_failure": "-XS"},
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Follow the pigeon",
            "description": "Wherever it goes, so do you.",
            "critical_success": "The pigeon leads you to a secret society of bird-lovers who throw you a party and give you a lifetime membership.",
            "success": "You follow it across town to a lovely old man on a park bench who apologises for the mix-up and buys you tea.",
            "mild_success": "You lose the pigeon halfway, but find a brilliant café you'd never seen before.",
            "mild_failure": "The pigeon leads you in circles for four hours and then sits on your head.",
            "failure": "Following the pigeon, you walk straight into a canal.",
            "critical_failure": "You follow it onto a rooftop. The pigeon flies away. You do not.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Followed a pigeon off a rooftop to find out about the spoons",
        },
        {
            "label": "Ignore it",
            "description": "Close the curtains. Spoons aren't your business.",
            "critical_success": "The letters stop. A month later you read that a secret plot about spoons has been stopped. You feel oddly proud.",
            "success": "The pigeon gives up after a few days. Life goes back to normal.",
            "mild_success": "The letters slow down, though the pigeon still taps on the window at Christmas.",
            "mild_failure": "The pigeon starts leaving the letters on your pillow instead. How is it getting in?",
            "failure": "The letters get more urgent and more frequent. You stop sleeping well.",
            "critical_failure": "A whole flock of pigeons arrives with letters. Your street is buried in tiny envelopes.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
