# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_secret_twin [relationships/after_rel_secret_twin.py]: get_your_own_twin on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Tuesday Twin

EVENT = {
    "id": "rel_secret_twin",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": ["dating", "married"]},
    "once": True,
    "title": "The Tuesday Twin",
    "description": (
        "{partner} sits you down and confesses: they have an identical "
        "twin, Morgan, and for as long as you've known them Morgan has been "
        "filling in on Tuesdays.\n\n"
        "You think about it. Tuesdays have always been your favourite day. "
        "Morgan is sitting in the next room, waving nervously."
    ),
    "options": [
        {
            "label": "Laugh it off",
            "description": "Honestly? It's quite funny.",
            "critical_success": "You laugh so hard that everyone joins in. Morgan becomes your best friend and Tuesdays become family dinner night.",
            "success": "You see the funny side. The three of you go to the pub. It's actually a great evening.",
            "mild_success": "You laugh, mostly. You insist on name badges for a while.",
            "mild_failure": "You laugh, then realise you told Morgan your PIN on a Tuesday. You stop laughing.",
            "failure": "You laugh too long. {partner} asks if you knew all along. You didn't. Now they're suspicious.",
            "critical_failure": "You laugh, then admit you did know, then admit you preferred Tuesdays. The room goes very quiet.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Morgan"},
            "text_variants": [
                {
                    "conditions": {"flags": ["open_relationship"]},
                    "success": "Given how you two run things, this is hardly the oddest arrangement. The three of you go to the pub and draw up a rota.",
                },
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "You laugh so hard that everyone joins in. Morgan becomes one of your favourite people and Tuesdays become family dinner night.",
                },
            ],
            "checks": {"happiness": 1, "social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Demand to know the truth",
            "description": "Wednesday? Thursday? Who is real?",
            "critical_success": "The truth comes out: it was only Tuesdays, and only because {partner} has a secret pottery class. They make you a beautiful vase.",
            "success": "{partner} answers every question honestly. You feel closer than ever, and slightly dizzy.",
            "mild_success": "You get most of the truth. Morgan admits to a few Fridays. You let it go.",
            "mild_failure": "The more you ask, the more confusing it gets. At one point you're not sure which one you're talking to.",
            "failure": "It turns out there's also a third one, Sam, who does bank holidays. You need a lie down.",
            "critical_failure": "It turns out you've been with Morgan all along and {partner} is the twin. Everybody's very sorry.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+L"},
        },
        {
            "label": "Get your own twin",
            "description": "Two can play at this game.",
            "critical_success": "Your cousin is your spitting image. Now you both get Tuesdays off. You've never been so well rested.",
            "success": "You find a lookalike at the bus stop. Tuesdays are now a holiday for everyone.",
            "mild_success": "Your lookalike is close enough, from a distance, in a dim room.",
            "mild_failure": "Your lookalike is a foot taller than you. {partner} just stares.",
            "failure": "Your lookalike and Morgan fall in love on the first Tuesday. Now nobody shows up on Tuesdays.",
            "critical_failure": "Your lookalike is better at being you than you are. Your family prefers them. So does your boss.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Your lookalike is better at being you than you are. Your family prefers them. So does your dentist.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "End it",
            "description": "That's far too many Tuesdays.",
            "critical_success": "You end it with dignity. A week later, you meet someone who is only one person every day. It's refreshing.",
            "success": "You end it calmly. It's sad, but you feel strong and clear-headed.",
            "mild_success": "You end it. Morgan sends you a card on Tuesdays. It's sweet, in a strange way.",
            "mild_failure": "You end it, but you can't tell whether it was {partner} or Morgan you said it to. You say it twice.",
            "failure": "You end it, and they both cry, in perfect unison. It's very hard to watch.",
            "critical_failure": "You end it with {partner}. Then Morgan asks you out. Then Sam does.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"partner": "single"},
            "failure_sets": {"partner": "single"},
        },
    ],
}
