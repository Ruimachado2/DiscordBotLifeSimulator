# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_caravan_gale [relationships/caravan_gale.py]: cuddle_up_and_play_board_games on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows rel_caravan_gale, when "cuddle_up_and_play_board_games" went badly.

EVENT = {
    "id": "after_rel_caravan_gale",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_caravan_gale",
        "option": "cuddle_up_and_play_board_games",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"]},
    "title": "Games Night at the Library",
    "description": "That board game in the gale was not a success, and the very rattle of dice now makes you flinch. Mrs Quill's notice says the library games night is **one player short**.",
    "options": [
        {
            "label": "Face your fear",
            "description": "Roll the dice",
            "critical_success": "You win every game and the prize hamper, which has a thick roll of notes tucked in the jam.",
            "success": "A happy evening. Dice are just dice again.",
            "mild_success": "You cope, gripping the table whenever a window rattles.",
            "mild_failure": "You suggest the table is tipping. It isn't.",
            "failure": "Someone says your word isn't a real word and your legs turn to jelly.",
            "critical_failure": "You leap up at a gust, the board flies and you're handed a laminated card.",
            "critical_success_effects": {"money": 150},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Be the official referee",
            "description": "All of the power, none of the dice",
            "critical_success": "Your rulings are so wise that people bring you disputes from other games, and biscuits.",
            "success": "You keep the peace all night.",
            "mild_success": "Only one person disputes you.",
            "mild_failure": "You rule that 'zyx' is a word, to be kind.",
            "failure": "Both sides agree you're wrong.",
            "critical_failure": "The argument gets so loud that everyone is shushed out into the rain, you first.",
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Read quietly in the corner",
            "description": "Books don't blow about",
            "critical_success": "You find a marvellous book and, inside it, a forgotten fiver that nobody claims.",
            "success": "A calm hour between the shelves.",
            "mild_success": "Nice, though the players keep asking you for words.",
            "mild_failure": "The book is about shipwrecks.",
            "failure": "A window bangs open and you're under the desk.",
            "critical_failure": "You drop a tea on a rare atlas. Mrs Quill says nothing, which is worse.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
