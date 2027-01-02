# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_busking_licence [bureaucracy/after_council_busking_licence.py]: argue_for_the_freedom_of_humming on a win (in 2 to 8 days)
#   after_council_busking_licence_badly [bureaucracy/after_council_busking_licence_badly.py]: argue_for_the_freedom_of_humming on a loss (in 2 to 8 days)
# --- End of story links ---

# Street performance licences

EVENT = {
    "id": "council_busking_licence",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council Busking Licence",
    "description": "You've been humming by the war memorial and a council officer has asked to see your performance licence. She says humming with feeling counts.",
    "options": [
        {
            "label": "Apply on the spot",
            "description": "An audition, apparently.",
            "critical_success": "You hum so beautifully that she weeps, stamps the licence and drops a note in your shoe.",
            "success": "You pass. You're now a licensed hummer, and there's loose change to prove it.",
            "mild_success": "You get a provisional licence, for quiet tunes only, and a few coppers.",
            "mild_failure": "You're licensed for one note. You pick a good one.",
            "failure": "You're refused because you were out of tune.",
            "critical_failure": "Your audition summons geese. You're fined for the geese.",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S", "success": "+XS", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Deny you were humming",
            "description": "That was the wind.",
            "critical_success": "She apologises for troubling you and reports the war memorial instead.",
            "success": "She can't prove it. She goes on her way.",
            "mild_success": "She lets it go, but writes something down.",
            "mild_failure": "You hum while denying it. She issues a written warning.",
            "failure": "A passer-by says it was you, and names the tune.",
            "critical_failure": "She has a recording. The town hall plays it at the staff party.",
            "conduct": "shifty",
            "difficulty": "hard",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Argue for the freedom of humming",
            "description": "Somebody has to.",
            "critical_success": "A crowd joins in. The council scraps the whole rule before the chorus is over.",
            "success": "You make your case well. Humming under a minute is now exempt.",
            "mild_success": "She agrees to look it up, and hums while she does.",
            "mild_failure": "You win the argument because of one tiny detail and the crowd gets bored.",
            "failure": "The rule turns out to be very old and very clear.",
            "critical_failure": "You're so carried away that you sing, which is a different and worse licence.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Apologise and go home",
            "description": "Hum indoors.",
            "critical_success": "She's so touched by your manners that she gives you a free licence anyway.",
            "success": "She thanks you warmly. It's a nice walk home.",
            "mild_success": "You go quietly, with the tune stuck in your head.",
            "mild_failure": "You make it ten yards before you start again, and have to apologise twice.",
            "failure": "You go home and can't hum at all for worrying who's listening.",
            "critical_failure": "Your apology is so long she books it as a spoken word performance, unlicensed.",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
