# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_cow_police_interview [alien_abduction/cow_police_interview.py]: return_her_to_the_farmer on extreme failure (next day)
#   alien_daisy_stargazing [alien_abduction/daisy_stargazing.py]: keep_her on a win (in 6 to 15 days), if its conditions hold
# --- End of story links ---

# A Cow Falls From the Sky

EVENT = {
    "id": "alien_returned_cow",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.4,
    "title": "A Cow Falls From the Sky",
    "description": "A cow drops gently out of a clear blue sky and lands in your garden. She's wearing a tiny silver medal and a look that says she's seen things.\n\nAbove, a faint ring of lights hovers, as if waiting to see what you'll do with her.",
    "options": [
        {
            "label": "Return her to the farmer",
            "description": "She's clearly someone's cow.",
            "critical_success": "The farmer is overjoyed. He's been looking for Daisy for six years. He gives you a year of free milk.",
            "success": "The farmer thanks you and gives you a big wedge of cheese.",
            "mild_success": "The farmer is pleased, but Daisy keeps staring up at the sky, mooing longingly.",
            "mild_failure": "The farmer says she's not his. She's not anyone's. She's from somewhere else now.",
            "failure": "Daisy refuses to walk anywhere and you have to carry her. Some of the way.",
            "critical_failure": "The farmer accuses you of stealing her in the first place. Daisy says nothing.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Keep her",
            "description": "Free cow. Free milk.",
            "critical_success": "Daisy is a wonderful cow. Her milk glows slightly and makes you feel ten years younger.",
            "success": "Daisy settles in, eats the hedge and gives excellent milk.",
            "mild_success": "Daisy settles in but only moos in a code of short and long sounds. The messages are quite rude.",
            "mild_failure": "Daisy eats the whole garden, then the shed, then wanders off through the gap. You're not sure cows eat sheds.",
            "failure": "Daisy kicks you in the shin, then looks at the sky as if asking for a lift home. She gets one.",
            "critical_failure": "The aliens come back for Daisy, scan your house for anything of equal weight and take the least valuable thing you own by mistake, if you own anything worth taking. Daisy stays. She looks smug.",
            "checks": {"health": 1, "happiness": 1},
            "money_lost": {"mild_failure": "-S"},
            "effects": {"happiness": "+M", "health": "+S"},
            "sets": {"pets": "+1"},
            "critical_failure_sets": {"pets": "+1", "flags": ["-item_any"]},
        },
        {
            "label": "Hold on to her as the beam comes back",
            "description": "Hitch a ride. What could go wrong?",
            "critical_success": "You and Daisy have the most magical flight of your life. The aliens drop you both home and say you're welcome any time.",
            "success": "You get a quick tour of the mothership. Daisy shows you round. She knows everyone.",
            "mild_success": "You get halfway up before the beam drops you. Daisy waves a hoof.",
            "mild_failure": "You fall off at the height of a bungalow. You land on the compost heap.",
            "failure": "You fall off from quite a lot higher than a bungalow.",
            "critical_failure": "The beam takes Daisy and lets go of you. At a great height. Over a motorway.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "intelligence": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Hitched a lift on a cow being returned to orbit",
        },
        {
            "label": "Ask Daisy what happened",
            "description": "She's looking at you like she wants to talk.",
            "critical_success": "Daisy tells you everything, in perfect English, then never speaks again. You're the wisest person you know.",
            "success": "Daisy moos in a way that somehow explains a lot. You feel strangely calm.",
            "mild_success": "Daisy moos thoughtfully. You think you understood a bit about black holes.",
            "mild_failure": "Daisy just chews. You spend an hour staring into her eyes. Nothing happens.",
            "failure": 'Daisy says one word, in English: "Run." She doesn\'t explain.',
            "critical_failure": "Daisy tells you the date the world ends. It's next Thursday. She's wrong, but you don't sleep for a week.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "critical_success_effects": {"intelligence": "=80:100"},
        },
    ],
}
