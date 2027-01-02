# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_peace_party [street_war/war_peace_party.py]: any option (in 6 to 16 days)
# --- End of story links ---

# After the peace: Pip, the one-time hostage, comes to stay the night.

EVENT = {
    "id": "neighbour_pip_sleepover",
    "title": "Pip's Sleepover",
    "conditions": {
        "flags": [
            "war_peace",
        ],
    },
    "after": {
        "event": "war_peace_party",
        "in_days": [
            6,
            16,
        ],
    },
    "description": "Znarf asks, very formally, on three copies of the same form, whether his small grey cousin Pip may stay the night. Pip is already on your step with a flask, a rolled-up blanket and last week's TV guide.",
    "options": [
        {
            "label": "Do a proper sleepover",
            "description": "Films, snacks, a den.",
            "critical_failure": "Pip's den takes off like a rocket with your duvet and most of your ceiling. The builder's bill is huge.",
            "failure": "Pip doesn't sleep. Pip has never slept. Neither do you.",
            "mild_failure": "Pip eats the remote and is very sorry about it.",
            "mild_success": "A nice evening. Pip circles everything good in the listings.",
            "success": "The best night in ages. Pip cries at the end of the film from three eyes.",
            "critical_success": "Pip leaves a thank-you gift under the pillow: a pebble of pure Grzlx gold.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {"critical_failure": -220},
        },
        {
            "label": "Teach Pip cards",
            "description": "It passed the time in the shed.",
            "critical_failure": "Pip is a card cheat. You lose your pocket money, your slippers and your pride.",
            "failure": "Pip can see through the backs of cards, which Pip considers normal.",
            "mild_failure": "You argue about the rules of snap until midnight.",
            "mild_success": "A few friendly hands and bed by ten.",
            "success": "Pip teaches you a game with four suns and you're weirdly good at it.",
            "critical_success": "You two win everything at the village card night the next day.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
            "money_lost": {"critical_failure": -80},
        },
        {
            "label": "Take Pip over to Mr Pemberton's",
            "description": "Old friends from the shed.",
            "critical_failure": "Mr Pemberton panics, locks Pip back in the shed out of habit and the peace wobbles badly.",
            "failure": "Pip steps on the ceremonial hat. There is a long silence.",
            "mild_failure": "Mr Pemberton makes tea and doesn't know what to say.",
            "mild_success": "They do the crossword together, not speaking. It's enough.",
            "success": "Mr Pemberton is so pleased he lends Pip the good hat for the night.",
            "critical_success": "He and Znarf stay up till dawn telling war stories, and you're the hero in every one.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
    "once": True,
}
