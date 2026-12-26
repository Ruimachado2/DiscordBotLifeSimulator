# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_mentor_reading_list [cast/mentor_reading_list.py]: accept_your_destiny on a win (in 5 to 14 days), if its conditions hold
# --- End of story links ---

# Meeting the mysterious mentor.

EVENT = {
    "id": "cast_mentor_chosen_one",
    "title": "The Chosen One",
    "description": (
        "A figure in a long coat steps out of the fog at the bus stop. It isn't "
        "foggy anywhere else.\n\n"
        "'I am {mentor},' they say. 'I have waited many years for you. You are the "
        "Chosen One.' They pause. 'Probably. I've been wrong before.'"
    ),
    "conditions": {"cast": {"mentor": "unmet"}},
    "options": [
        {
            "label": "Accept your destiny",
            "description": "It was always going to be you.",
            "critical_success": "{mentor} bows deeply and hands you a mysterious key. 'Your training begins tomorrow.' You feel taller already.",
            "success": "{mentor} nods, pleased. 'At last.' They give you a reading list. It is very long, and partly in runes.",
            "mild_success": "{mentor} agrees you're the one, then checks a crumpled photo and says 'close enough'.",
            "mild_failure": "{mentor} looks at you closely and sighs. 'Hmm. We'll see.' They take your number anyway.",
            "failure": "{mentor} realises they've got the wrong bus stop, apologises, and takes your number in case it's you after all.",
            "critical_failure": "{mentor} declares you 'the Chosen One's slightly worse cousin' and walks off into the fog. Then comes back for their hat.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "sets": {"cast": {"mentor": "+2"}},
            "failure_sets": {"cast": {"mentor": "-1"}},
        },
        {
            "label": "Ask for proof",
            "description": "Chosen for what, exactly?",
            "critical_success": "{mentor} makes the bus arrive on time with a wave of their hand. You've never seen anything so powerful. You are in.",
            "success": "{mentor} tells you three things about yourself nobody knows. You're a believer, mostly.",
            "mild_success": "{mentor} guesses your star sign. They're right, but so is everyone eventually.",
            "mild_failure": "{mentor} tries to show you a magic trick. The coin goes down a drain.",
            "failure": "{mentor} is offended at being questioned and lectures you on 'the ancient ways' until your bus leaves without you.",
            "critical_failure": "{mentor} vanishes in a puff of smoke, mostly to make a point. Your eyebrows go with them.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"mentor": "+1"}},
            "failure_sets": {"cast": {"mentor": "-1"}},
        },
        {
            "label": "Get on the bus",
            "description": "You have places to be.",
            "critical_success": "You get on the bus. {mentor} is already sitting in your seat. 'I like your style,' they say. You're stuck with them now.",
            "success": "You get on the bus. {mentor} gets on too, and talks about destiny all the way to your stop. It's quite interesting.",
            "mild_success": "You get on the bus. At every stop, {mentor} is waiting on the pavement, waving. Every single stop.",
            "mild_failure": "The bus doesn't come. You stand there with {mentor}, in silence, for twenty minutes.",
            "failure": "You get on the wrong bus to avoid them. {mentor} is the driver.",
            "critical_failure": "You get on the bus, but your coat gets caught in the door. {mentor} runs alongside, shouting about destiny.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"mentor": "+0"}},
            "failure_sets": {"cast": {"mentor": "+0"}},
        },
    ],
}
