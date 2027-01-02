# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_gaz_doubles [sports_and_competitions/gaz_doubles.py]: accept_and_spin_like_a_maniac, play_dirty_with_a_tactical_cough on a win (in 6 to 15 days)
# --- End of story links ---

# The Table Football Rematch

EVENT = {
    "id": "sport_table_football_rematch",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Table Football Rematch",
    "description": (
        "In the corner of the pub is a table football machine with one bent goalie and a very old, battered ball. A man called Gaz beat you here once, 10-9, and still talks about it at every event, whatever has happened since.\n\nHe is at the bar now, rolling his wrists. 'Rematch?' he says. It is not really a question."
    ),
    "options": [
        {
            "label": "Accept and spin like a maniac",
            "description": "Rotate those rods. Rotate them all.",
            "critical_success": "You win 10-0 with a spin so wild the ball briefly leaves the table. The pub chants your name and Gaz shakes your hand with tears in his eyes.",
            "success": "You win a close one and the pub erupts. Gaz is polite about it, although he stares at the ball for a long time.",
            "mild_success": "You win 10-9, which is what you wanted, and Gaz says it doesn't count because of a wobble.",
            "mild_failure": "You lose 10-9, again. Gaz is delighted and the table looks very pleased with itself.",
            "failure": "You spin so hard that the rod catches your wrist and you drop your drink, and the game.",
            "critical_failure": "The rod comes off in your hand, catches you on the nose and breaks the table, which you pay for. Gaz claims the win on 'technical grounds'.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "money_lost": {"critical_failure": -40},
        },
        {
            "label": "Play dirty with a tactical cough",
            "description": "Gaz has a weakness. It's called concentration.",
            "critical_success": "You cough at the perfect moment, Gaz misses and the pub assumes it was luck. It was art.",
            "success": "The cough works twice and you win. You are quietly proud of it, and quietly ashamed too.",
            "mild_success": "You only just get a draw and say that really you won. Gaz calls it a draw.",
            "mild_failure": "The coughing is spotted and you are told to 'cut it out'. You lose a point and a little dignity.",
            "failure": "You really do start coughing and cannot stop. Someone brings you water and a slightly embarrassed pat on the back.",
            "critical_failure": "Gaz coughs back, louder. A whole pub of strangers joins in. The match descends into a choir of throat noises.",
            "checks": {"social": 1},
            "effects": {"social": "-S", "happiness": "+S"},
        },
        {
            "label": "Suggest a doubles match",
            "description": "Gaz needs a partner. It might as well be a stranger.",
            "critical_success": "You and a stranger in a bobble hat get on perfectly and win easily. You swap numbers, then stories.",
            "success": "Doubles is great fun. Your new partner is brilliant and you win, then argue happily about the last goal.",
            "mild_success": "Doubles ends in a draw and a round of drinks. Both teams claim they should have won.",
            "mild_failure": "Your partner is excellent, but at a different game. You are both playing offence and nobody is guarding the goal.",
            "failure": "Your partner turns out to be Gaz's cousin and plays for him. You lose by a mile.",
            "critical_failure": "Your partner leaves halfway, for the toilets. They are not seen again. You lose because you have no partner.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
        },
        {
            "label": "Decline gracefully",
            "description": "Some rivalries are best left in the past.",
            "critical_success": "Gaz is so impressed by how grown-up you are that he buys you a drink and forgets the grudge. You are even given the good bar stool.",
            "success": "You decline kindly and Gaz shrugs. The evening is calm, and the table stays quiet.",
            "mild_success": "You avoid the match, and Gaz tells everyone about the last one. It is still, somehow, a victory.",
            "mild_failure": "Gaz says this means he wins, and gives himself a sort of trophy: a beer mat with 'GAZ' written on it.",
            "failure": "Gaz turns this into a story about how you ran away. You hear it three times, and each time you are a bit faster.",
            "critical_failure": "A silence falls over the pub. Someone dims the lights. A man whispers 'coward' and the jukebox plays a sad song.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
    ],
}
