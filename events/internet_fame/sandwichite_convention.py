# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_sandwich_convention [internet_fame/after_net_sandwich_convention.py]: run_the_merch_stand on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# SandwichCon
# Follow-up to The Prophecy of the Soggy Sandwich.

EVENT = {
    "id": "net_sandwich_convention",
    "conditions": {"flags": ["cult_following"]},
    "weight": 2,
    "once": True,
    "title": "SandwichCon",
    "description": (
        "The Sandwichites never went away. They've rented a conference "
        "centre for the first annual SandwichCon, and you are the "
        "keynote speaker whether you like it or not.\n\n"
        "There's a 12-metre baguette statue of you in the lobby. It has "
        "your face. It does not have your nose quite right."
    ),
    "options": [
        {
            "label": "Give the keynote",
            "description": "Twenty minutes on the meaning of bread.",
            "critical_success": "As your keynote ends, a gust of wind makes the baguette statue bow. The crowd sees a miracle and gives you an hour-long standing ovation.",
            "success": "Your speech, 'Lettuce Begin', gets a ten-minute standing ovation. Someone tattoos your quote on their arm, spelled correctly.",
            "mild_success": "Your speech goes down well until you mispronounce 'ciabatta'. The applause is loud but slightly confused.",
            "mild_failure": "You lose your notes and speak from memory. It's mostly about your bus journey here. They clap politely and check their watches.",
            "failure": "You accidentally reveal you prefer wraps. Gasps. A man faints. The baguette statue is quietly turned to face the wall.",
            "critical_failure": "You trip at the podium and knock the head off the baguette statue. Someone shouts 'The prophecy is broken!' and a schism begins before lunch.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+L", "happiness": "+L", "stress": "+S"},
        },
        {
            "label": "Run the merch stand",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "net_post_cult",
                                "option": "reveal_what_the_sandwich_did",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You sell 4,000 'Justice For The King' shopping bags, for the king your tuna sandwich betrayed, and sign bread crusts for a queue that goes round the building.",
                    "failure": "You price everything in pence. A fan asks what the sandwich did and you've forgotten your own story. You make £11.",
                }
            ],
            "description": "Holy objects, £20 each.",
            "critical_success": "You sell out of everything, including the stand itself. Someone even buys the paper roll from your till as a holy object. You need a second suitcase for the money.",
            "success": "You sell 4,000 'The Sandwich Knows' shopping bags and sign bread crusts for a queue that goes round the building twice.",
            "mild_success": "You sell plenty, but the card machine is down. You take payment in coins, IOUs and one rather nice cheese.",
            "mild_failure": "Half the stock says 'The Sandwitch Knows'. You sell a few to people who think it's a witch thing.",
            "failure": "You price everything in pence by mistake. You sell out in eight minutes and make £11.",
            "critical_failure": "A wasp lands on the till, you knock the stand over, and the crowd thinks it means everything is free. You give away 4,000 shopping bags.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"money": "+M", "social": "+S"},
        },
        {
            "label": "Hide inside the statue",
            "description": "The baguette is hollow. Probably.",
            "critical_success": "Inside the baguette there's a cushion and a spare sandwich. You speak through its mouth all day, and the crowd thinks the statue is giving blessings.",
            "success": "You watch the whole convention through the baguette's eyes, eat the walls when peckish, and have a lovely day.",
            "mild_success": "You hide successfully, but the baguette is a garlic one. You emerge at midnight smelling like an Italian restaurant.",
            "mild_failure": "You get stuck in the baguette's arm and have to wave at the crowd all day so you look like part of the statue.",
            "failure": "A seagull gets in through the nostril. You burst out mid-ceremony, covered in feathers. They call it The Second Coming.",
            "critical_failure": "Devotees tear off pieces of the statue for luck. By lunchtime it's mostly gone, and you're standing in the lobby holding a crust, in your pants.",
            "checks": {"health": 1},
            "effects": {"stress": "-M", "happiness": "+M"},
        },
        {
            "label": "Announce a new prophecy",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_future_comments"}]},
                    "success": "You declare 'the soup is coming', because someone from next week told you. The room goes wild. A soup company offers a seven-figure sponsorship.",
                    "failure": "A rival prophet declares 'the soup is NOT coming'. Your account from next week has gone strangely quiet. The schism lasts nine hours.",
                }
            ],
            "description": "Season two of the sandwich saga.",
            "critical_success": "You declare 'the soup is coming' and a soup lorry pulls up outside at that exact moment. People faint. You sign the deal on its bonnet.",
            "success": "You declare 'the soup is coming'. The room erupts. A soup company offers you a seven-figure sponsorship.",
            "mild_success": "The room loves the prophecy, but the soup company pays mostly in soup. You now own 2,000 tins of minestrone and a little money.",
            "mild_failure": "Nobody understands 'the soup is coming', and half the crowd goes off to look for it. They come back hours later, damp and suspicious.",
            "failure": "A rival prophet in the crowd declares 'the soup is NOT coming'. The schism lasts nine hours and involves a food fight.",
            "critical_failure": "You declare 'the soup is coming'. A soup lorry crashes into the lobby. The baguette statue drowns in curry soup, and everyone blames you.",
            "conditions": {"social": {"min": 50}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "happiness": "+M", "social": "+M"},
        },
    ],
}
