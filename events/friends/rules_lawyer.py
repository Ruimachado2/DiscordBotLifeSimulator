# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_rules_lawyer [friends/after_friend_rules_lawyer.py]: let_them_win on a win (in 2 to 8 days)
#   after_friend_rules_lawyer_badly [friends/after_friend_rules_lawyer_badly.py]: let_them_win on a loss (in 2 to 8 days)
# --- End of story links ---

# The Rules Lawyer

EVENT = {
    "id": "friend_rules_lawyer",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Rules Lawyer",
    "description": (
        "Game night. One of your friends has read the rulebook. All of it. "
        "Including the appendix. They have stopped the game three times to "
        "say 'actually, according to page forty...'\n\n"
        "It is a game about farming. The farm is going very slowly."
    ),
    "options": [
        {
            "label": "Argue the rules back",
            "text_variants": [
                {
                    "conditions": {"experiences": ["degree"]},
                    "success": "Three years of footnotes were good for something. You cite page forty-one back at them. A nod of respect.",
                    "failure": "You begin 'at university we were taught'. You lose the argument, the game and the sheep.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_rules_review",
                                "option": "argue_for_laughter",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You have beaten a warden's laminate. A board game is nothing. They give you a nod of respect.",
                    "failure": "You bring up your triumph at the rules review. They ask to see the minutes, and you lose the sheep.",
                },
            ],
            "description": "Two can read a rulebook.",
            "critical_success": "You find a footnote that overrules them. They shake your hand, and the group applauds the best debate ever held over a cardboard sheep.",
            "success": "You win the point with a clever reading. They give you a nod of respect and the game moves on.",
            "mild_success": "You draw the argument. It is declared 'ambiguous' and the group settles it with a coin.",
            "mild_failure": "You argue well but you have the wrong edition of the rules. A pause follows.",
            "failure": "You lose the argument and the game in the same minute. The sheep are not yours any more.",
            "critical_failure": "You quote a rule that doesn't exist. They find the page and read it out loud, slowly, in front of all.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Propose house rules",
            "description": "Simplify. Make it fun again.",
            "critical_success": "Your house rules are so good that everyone insists on using them from now on. The Rules Lawyer writes them up in a binder.",
            "success": "The group votes for your rules. The Rules Lawyer sighs, then enjoys it despite themselves.",
            "mild_success": "A few of your rules pass. The rest go to a committee, which is the Rules Lawyer.",
            "mild_failure": "Your house rules are adopted but cause a bigger argument than the real ones did.",
            "failure": "The Rules Lawyer says house rules are a 'slippery slope'. They leave to find the manual.",
            "critical_failure": "Your rules turn out to give you a huge advantage. The group notices and the game ends in a fight over barley.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Let them win",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_board_game"}]},
                    "success": "After the great family board game, this is nothing. You let them win and they are so pleased they stop correcting people.",
                    "failure": "You've seen what games night can do to a family, so you throw it far too hard. They ask if you are all right.",
                }
            ],
            "description": "It's the quickest route to a snack.",
            "critical_success": "They win with great dignity and give a small speech. Everyone is so relieved that the night ends in cake.",
            "success": "They win, and they are so pleased that they stop correcting people. Peace has been bought for the price of a turnip.",
            "mild_success": "They win, and then explain at length how they did it. Still, the game is over.",
            "mild_failure": "They win but say it was 'too easy'. They want another game right now.",
            "failure": "You lose so badly it's almost suspicious. They ask if you are all right.",
            "critical_failure": "You lose, and they pick the game again next week. And the week after. There is a rota.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "-XS"},
        },
        {
            "label": "Suggest a different game",
            "description": "Something with fewer pages.",
            "critical_success": "You bring out a game of charades. The Rules Lawyer is magnificent at it, and the night is the best in months.",
            "success": "You pick a card game that has one page of rules. The whole group relaxes, even the lawyer.",
            "mild_success": "Everyone agrees, but the Rules Lawyer has brought a rulebook for that one too. It is only four pages.",
            "mild_failure": "The new game turns out to have a complicated variant. The Rules Lawyer is delighted.",
            "failure": "The game you choose has missing pieces. The lawyer notices at once and makes a list.",
            "critical_failure": "You picked a game they wrote a long email about. They bring the email. They read it out.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+XS"},
        },
    ],
}
