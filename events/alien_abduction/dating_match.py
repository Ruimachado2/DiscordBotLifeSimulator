# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_meet_the_parents [alien_abduction/meet_the_parents.py]: go_for_dinner on a win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# Not From Round Here

EVENT = {
    "id": "alien_dating_match",
    "stages": ["young_adult", "adult"],
    "weight": 0.4,
    "conditions": {"partner": "single"},
    "title": "Not From Round Here",
    "description": "You've matched with someone on a dating app. Their profile says: \"Loves long walks, good conversation and absorbing the sun directly. Not from round here (Andromeda).\"\n\nTheir picture is a bit blurry. They have quite a lot of eyes. They've asked you out.",
    "options": [
        {
            "label": "Go for dinner",
            "description": "Somewhere public. With a good menu.",
            "critical_success": "It's the best date of your life. They're funny, kind and pay the bill with a gold coin the size of a plate. By the end of the night you're dating.",
            "success": "A lovely evening. They order everything on the menu and eat the menu too. You laugh all night, and by dessert you're officially dating.",
            "mild_success": "Nice date, but they keep asking the waiter what he'd taste like. They text afterwards: 'Same time next moon?' and, somehow, you say yes.",
            "mild_failure": "They eat the candle and set off the fire alarm. You split the bill and the blame.",
            "failure": "They spend the whole evening scanning you with a little light. You go home feeling studied.",
            "critical_failure": "They eat the waiter. Only briefly. He's fine. The restaurant bans you both.",
            "checks": {"social": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"happiness": "+L", "social": "+M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Go back to their place",
            "description": "It's a bit far, they say.",
            "critical_success": "Their place is a crystal palace on a ringed planet. You have the time of your life and they fly you home by breakfast.",
            "success": "Their place is a spaceship parked by the side of the road. It's very cosy. You get home at dawn, full of happy feelings.",
            "mild_success": "Their place is lovely but the gravity is wrong. You spend the evening stuck to the ceiling.",
            "mild_failure": "Their place is a long way away. You get home a week later with no idea where your phone is.",
            "failure": "Their place has no air. They forgot humans need air. You come home blue and very cross.",
            "critical_failure": "Their place is a planet made of gas. There is nowhere to stand and not much time to enjoy the view.",
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M"},
            "failure_effects": {"health": -30},
            "deadly": "Went back to their place, which was a gas giant",
        },
        {
            "label": "Ask for a better photo",
            "description": "Just to be sure.",
            "critical_success": "They send a gorgeous photo, all eyes sparkling. You realise they're out of your league. You ask for a date anyway and they say yes, with every single one of them.",
            "success": "The new photo is clear. They're actually rather beautiful. You arrange a coffee.",
            "mild_success": "The new photo is clearer, but there are even more eyes than you thought. You're still thinking about it.",
            "mild_failure": "They send a photo of the Andromeda galaxy. You don't know which bit they are.",
            "failure": "They send a photo of you, taken from your garden, last night. You unmatch.",
            "critical_failure": "They send a photo of you, taken from inside your wardrobe. They're still there.",
            "critical_failure_effects": {"stress": 40},
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
            "critical_failure_sets": {"flags": ["mood_paranoid"]},
        },
        {
            "label": "Unmatch politely",
            "description": "You're just not ready for long distance.",
            "critical_success": "They take it graciously and send you a star as a farewell gift. A real one. You can see it from your window.",
            "critical_success_sets": {"flags": ["item_never_quite_dark_star"]},
            "success": "They say they understand and wish you luck. Lovely, really.",
            "mild_success": "They say they understand, then like all your old photos.",
            "mild_failure": 'They don\'t understand "unmatch" and keep sending you pictures of nebulas.',
            "failure": "They take it badly and your phone screen is covered in eyes for a week.",
            "critical_failure": "They take it very badly and tell their whole galaxy. You're now blocked by all of Andromeda.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
