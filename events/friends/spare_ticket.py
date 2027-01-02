# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_spare_ticket [friends/after_friend_spare_ticket.py]: draw_straws on a win (in 2 to 8 days)
#   after_friend_spare_ticket_badly [friends/after_friend_spare_ticket_badly.py]: draw_straws on a loss (in 2 to 8 days)
# --- End of story links ---

# The Spare Ticket

EVENT = {
    "id": "friend_spare_ticket",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Spare Ticket",
    "description": (
        "You have one spare ticket to a gig on Saturday. Three friends have found out. All three are acting very casual about it, in a way that is not casual at all.\n\n"
        "One has brought you a coffee. One has complimented your shoes. One has simply stared."
    ),
    "options": [
        {
            "label": "Pick the one who loves the band most",
            "description": "Fair: the biggest fan gets it.",
            "critical_success": "Your friend cries when they get it, and the other two respect the logic. You have never felt so wise and so loved.",
            "success": "The big fan is overjoyed. The other two grumble, then admit it was fair.",
            "mild_success": "It goes to the biggest fan. The others pretend not to mind and are sulky for an afternoon.",
            "mild_failure": "The fan turns out to know only one song. The other two know that and say so.",
            "failure": "Your pick is revealed as a fan of a different band. They bring a banner for the wrong act.",
            "critical_failure": "Your pick brings a megaphone. You are all asked to leave before the first band has even finished setting up.",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "The biggest fan is {friend}, obviously. The other two grumble, then admit best friends are best friends.",
                    "mild_success": "You pick {friend}. The others say 'of course you did' in a tone.",
                    "failure": "You pick {friend}, who it turns out has been pretending to like the band since 2019.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M"},
        },
        {
            "label": "Draw straws",
            "description": "Fate decides.",
            "critical_success": "The winner is the one who really needed a night out. The other two are cheery and make a pact to see the next show together.",
            "success": "A clean, fair draw. Nobody argues. There is one small sob, but it passes.",
            "mild_success": "Straws are drawn and the right person wins. The others tell you it was rigged, with smiles.",
            "mild_failure": "The straws were uneven. One of them was a cocktail stick. Somebody calls for a recount.",
            "failure": "The draw ends in a dispute over what a straw is. A short, loud one.",
            "critical_failure": "You lose the tickets in the draw, and the straws, and a friend for the rest of the week.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Sell it to a stranger",
            "conduct": "selfish",
            "description": "Keep the peace and make a profit.",
            "critical_success": "A very happy stranger pays double and also buys you a drink. Your friends thank you for staying out of it, and for the pizza.",
            "success": "You sell at a fair price. The money pays for a nice night in, and nobody is cross.",
            "mild_success": "A tidy sale, and a short sulk from one friend who feels left out.",
            "mild_failure": "The buyer argues the price down to a fiver and a packet of mints.",
            "failure": "The 'stranger' is a friend of a friend and everyone knows by teatime. You are the story.",
            "critical_failure": "The ticket turns out to be for the wrong date. You have sold a stranger a very expensive piece of paper.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "+S", "social": "-S"},
            "money_gained": {"mild_failure": 5},
        },
        {
            "label": "Take all three and buy more",
            "description": "No one gets left behind.",
            "critical_success": "You find two cheap tickets at the door and the whole gang goes. It is the best night of the year and a lot of singing.",
            "success": "You manage to buy two tickets at a fair price. Everybody goes. It is a tremendous night.",
            "mild_success": "You buy two tickets with a bit of a squeeze. The view is a pillar, but it is a nice pillar.",
            "mild_failure": "The tickets cost a bit more than you thought. You eat noodles for a week.",
            "failure": "The extra tickets are for the standing area and one of your friends has a bad knee. They hold a bag all night.",
            "critical_failure": "The extra tickets are fake. You find out at the door, with three friends and a crowd behind you.",
            "checks": {"money": 1},
            "effects": {"money": "-M", "social": "+M", "happiness": "+M"},
        },
    ],
}
