# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_alien_door_to_door_hoover [alien_abduction/after_alien_door_to_door_hoover.py]: say_you_re_not_interested on a win (in 2 to 8 days)
#   after_alien_door_to_door_hoover_badly [alien_abduction/after_alien_door_to_door_hoover_badly.py]: say_you_re_not_interested on a loss (in 2 to 8 days)
# --- End of story links ---

# The Hoover from Beyond

EVENT = {
    "id": "alien_door_to_door_hoover",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.3,
    "title": "The Hoover from Beyond",
    "description": (
        "A polite grey figure in a tiny tie is on your doorstep with a "
        "suitcase. Behind it, a saucer is parked across two driveways.\n\n"
        '"Good afternoon. May I take ten minutes of your time to show you '
        "the Hoovermatic 9000? It sucks up dust, crumbs and, if you are not "
        'careful, Thursday."'
    ),
    "options": [
        {
            "label": "Let it demonstrate",
            "description": "Ten minutes. What could go wrong?",
            "critical_success": "The show cleans the whole house, the gutters and an old quarrel you'd forgotten. The alien leaves a free sample and a lovely feeling.",
            "success": "The living room has never looked better. You don't buy anything, but you do get a free dustpan from a different galaxy.",
            "mild_success": "It cleans one rug beautifully and then politely refuses to do any more without a deposit.",
            "mild_failure": "It sucks up a sock, two coins and the afternoon. You still can't find the sock.",
            "failure": "The Hoovermatic eats the edge of the carpet and sulks in the corner. The alien blames your carpet.",
            "critical_failure": "It sucks up Thursday after all. You lose a whole day and the bills are somehow still due.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": -1},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_alien_loyalty_card"]},
                    "success": "The alien salesperson spots your loyalty card on the side. 'A valued abductee!' The living room has never looked better and you get the free dustpan and a stamp.",
                    "failure": "The Hoovermatic eats the edge of the carpet, then has a good go at your loyalty card. You get it back slightly fluffy, and the alien blames your carpet.",
                }
            ],
        },
        {
            "label": "Ask for a lower price",
            "key": "haggle_for_a_discount",
            "description": "Nobody pays the full price.",
            "critical_success": "The alien admires your nerve and knocks off three quarters. You get a hoover and a handshake that tingles.",
            "success": "You settle on a price that includes a free filter and a small cheerful noise it makes when it's full.",
            "mild_success": "You shave a little off the price, mostly by pretending to leave. The alien lets you win, you think.",
            "mild_failure": "The alien is much better at arguing prices. You buy extra insurance for it without knowing why.",
            "failure": "The price goes up every time you speak. You hand over the money just to make it stop.",
            "critical_failure": "You argue about the price in the car park for two hours and agree to a hoover, a spare hoover and a monthly delivery of bags.",
            "money_lost": {"critical_failure": -200},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "money": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Say you're not interested",
            "description": "Close the door. Politely.",
            "critical_success": "The alien nods, bows and leaves a leaflet for a local charity of lost hoover bags. It is oddly moving.",
            "success": "The alien thanks you for your honesty and moves on to number twelve. You hear a very loud vacuum noise a minute later.",
            "mild_success": "It leaves, though not before putting a leaflet through the door and a small hum in the letterbox.",
            "mild_failure": "It takes the news badly and sits on your wall sighing for an hour.",
            "failure": "It puts a foot in the door and recites the features. All of them. In order.",
            "critical_failure": "It cannot be dislodged. It sets up camp on your doormat and keeps pointing out dust.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Sell it your old hoover",
            "description": "Selling the old one is the oldest trick.",
            "critical_success": "The alien is thrilled by your very old hoover and counts note after note into your hand. It calls it 'classic Earth machinery'.",
            "success": "It gives you a few pounds and a coupon for your own old hoover. A fair trade, strangely.",
            "mild_success": "It offers a pound and looks very sorry about it. You take it.",
            "mild_failure": "It examines the hoover and hands it back with a look of deep pity.",
            "failure": "It tries to switch yours on, blows a fuse and bills you for the fuse.",
            "critical_failure": "It takes the old hoover for a museum on its planet and makes you pay for the honour.",
            "checks": {"social": 1},
            "critical_success_effects": {"money": 200},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
