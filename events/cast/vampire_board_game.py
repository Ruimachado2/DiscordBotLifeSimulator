# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_vampire_rematch [cast/vampire_rematch.py]: invite_him_in, play_on_the_doorstep on a win (in 5 to 15 days), if its conditions hold
# --- End of story links ---

# A lonely, old-fashioned vampire turns up with a board game, hoping to be
# asked in. For human characters only: vampires need no introducing to him.

EVENT = {
    "id": "cast_vampire_board_game",
    "title": "A Gentleman With a Box of Ludo",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"cast": {"vampire": "unmet"}, "form": ["human"]},
    "description": "It's late. A very pale gentleman stands on the step in a fine old coat, holding a box of Ludo from 1896.\n\n'{vampire},' he says, with a small bow. 'It takes two. I don't suppose...' He looks at the threshold, and waits.",
    "options": [
        {
            "label": "Invite him in",
            "description": "It's cold out there.",
            "critical_success": "{vampire} stands very still in the hall, quite overcome. He plays like an angel, loses on purpose and leaves you a silver button worth a small fortune.",
            "success": "A lovely evening. He wipes his feet for a full minute and washes up before he goes.",
            "mild_success": "He's charming, if slow. One turn takes him most of an hour.",
            "mild_failure": "He talks about 1896 until the birds start.",
            "failure": "He takes the rules very seriously, and you move a counter wrongly. It's a frosty night indoors.",
            "critical_failure": "You serve garlic bread. He leaves through a closed window, and you pay the glazier.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "sets": {"cast": {"vampire": "+2"}, "rep": {"vampires": "+1"}},
            "failure_sets": {"cast": {"vampire": "+1"}},
        },
        {
            "label": "Play on the doorstep",
            "description": "Coats on. Board on a bin lid.",
            "critical_success": "It's the best night he's had in a century. He says so, twice, and means it.",
            "success": "You play under the porch light. He is delighted to be played with at all.",
            "mild_success": "You manage one game before your fingers go numb. He is grateful for the one.",
            "mild_failure": "The wind takes the dice. You spend the night looking in the gutter.",
            "failure": "You catch a chill. He apologises in long, old-fashioned sentences while you shiver.",
            "critical_failure": "The board blows into the road and under a lorry. He is silent. It was 1896.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "sets": {"cast": {"vampire": "+1"}},
            "failure_sets": {"cast": {"vampire": "-1"}},
        },
        {
            "label": "Ask a few questions first",
            "description": "Such as why it has to be this late.",
            "critical_success": "He answers each one with such charm and candour that you end up with a friend and a history lesson.",
            "success": "His answers are polite and nearly complete. You arrange a game for another night.",
            "mild_success": "He avoids the one about mirrors, but seems pleased to chat.",
            "mild_failure": "Your questions get rather personal. He studies the doormat.",
            "failure": "You ask his age. It simply isn't done.",
            "critical_failure": "You hold up a mirror to check. He is deeply, permanently wounded.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"vampire": "+1"}},
            "failure_sets": {"cast": {"vampire": "-2"}, "rep": {"vampires": "-1"}},
        },
        {
            "label": "Say not tonight",
            "description": "Kindly, through the gap.",
            "critical_success": "He is so charmed by your manners that a hand-written thank-you and a box of very old chocolates arrive next evening.",
            "success": "'Another time,' he says, bows and goes without any fuss.",
            "mild_success": "He goes, though he looks back from the gate. Twice.",
            "mild_failure": "He waits on the step a while, in case you change your mind.",
            "failure": "He goes home alone in the rain. You feel dreadful.",
            "critical_failure": "You slam the door on his fingers. The vampires hear about your manners.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "sets": {"cast": {"vampire": "+1"}},
            "failure_sets": {"cast": {"vampire": "-1"}, "rep": {"vampires": "-1"}},
        },
    ],
}
