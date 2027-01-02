# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wolf_night_supermarket [werewolf/night_supermarket.py]: help_the_night_cleaner on a win (in 3 to 9 days)
# --- End of story links ---

# Days after helping the night cleaner in Aisle Seven.

EVENT = {
    "id": "wolf_cleaner_job_offer",
    "forms": ["werewolf"],
    "once": True,
    "after": {
        "event": "wolf_night_supermarket",
        "option": "help_the_night_cleaner",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "title": "The Night Cleaner Remembers",
    "description": "A man with a mop is standing at your door. You've never seen him before with human eyes, but you know that singing. 'I'd know those ears anywhere,' says the night cleaner from Aisle Seven. 'Manager says I need an assistant. Good one. Doesn't mind floors.'",
    "options": [
        {
            "label": "Take the moonlit shifts",
            "description": "Once a month. Paid in notes and ham.",
            "critical_success": "The floors have never shone like it. There's a bonus, a name badge reading 'GOOD BOY' and a whole ham at Christmas.",
            "success": "You do the shifts, and you earn good money.",
            "mild_success": "You do the shifts, mostly, and eat some of the wages off the shelves.",
            "mild_failure": "You shed into the floor polisher. It never recovers.",
            "failure": "The manager watches the security footage all the way through. You're let go.",
            "critical_failure": "You mop the whole shop with your own tail and then can't stop chasing it.",
            "checks": {"fitness": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Invite him in for a cup of tea",
            "key": "invite_him_in_for_a_brew",
            "description": "He sang to you when you were lost.",
            "critical_success": "He tells you he has worked nights for thirty years and you're the best company he's had. You have a friend who never asks about the fur.",
            "success": "A long, easy chat about floor wax and moons.",
            "mild_success": "He stays too long and sings the whole way through the second cup.",
            "mild_failure": "He sits on the sofa and stands up covered in fur. He is not pleased.",
            "failure": "He asks if you've thought about a flea collar. Things become awkward.",
            "critical_failure": "He mops your kitchen unasked and throws out your best rug.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+M"},
        },
        {
            "label": "Deny ever being a wolf",
            "conduct": "shifty",
            "description": "What ears?",
            "critical_success": "You're so convincing he apologises and leaves you a voucher for the meat counter.",
            "success": "He winks, taps his nose and goes. Your secret is safe.",
            "mild_success": "He leaves a sausage on the step, just to see.",
            "mild_failure": "He leaves a sausage on the step. You pick it up with your mouth. He saw.",
            "failure": "He produces a till receipt with a paw print on it.",
            "critical_failure": "Halfway through denying it, you bark at his mop.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Teach him to howl along",
            "description": "His singing needs something.",
            "critical_success": "The duet is so lovely the whole street comes out in dressing gowns to listen.",
            "success": "He picks it up quickly. Thirty years of singing to cereal has trained him well.",
            "mild_success": "His howl is more of a cough, but he's trying.",
            "mild_failure": "A dog three doors down joins in and will not stop.",
            "failure": "The neighbours bang on the walls with shoes.",
            "critical_failure": "His howl summons something from the woods that wants the mop.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
