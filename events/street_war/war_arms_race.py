# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_leak [street_war/war_leak.py]: any option (next day)
# Always books:
#   war_hostage [street_war/war_hostage.py]: any option (next day)
# --- End of story links ---

# The Street War, part five (after war_leak): both sides arm up. Two options
# need a side flag, two are open to everyone. Leads to war_hostage.

EVENT = {
    "id": "war_arms_race",
    "title": "The Arms Race",
    "description": (
        "Overnight the street has gone from 'quietly rude' to 'openly angry'. The residents' association has put an old fête gnome cannon on top of the bus shelter. Somebody has named it 'Doreen'. It's not the same Doreen.\n\nIn the saucer, the engineers have shown off the Mild Inconvenience Ray. It doesn't hurt. It makes everything take slightly longer. Queues, kettles, the last bit of a sandwich. Everyone is terrified."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Help the street fix the gnome cannon",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "diy_hardware_aisle",
                                "option": "ask_the_man_in_the_apron",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "One of the washers from aisle nine works perfectly. The cannon is aimed at the saucer's third window.",
                },
            ],
            "description": "It's a bit rusty. It needs oil and a firm hand.",
            "conditions": {"flags": ["war_side_street"]},
            "critical_success": "The cannon works so well it fires a gnome a mile. It lands in a field. The field gives it a cheer. The street is thrilled.",
            "success": "The cannon is fixed, oiled and aimed at the saucer's third window. The street gives you a cheer, and a sandwich.",
            "mild_success": "The cannon works, if you don't stand in front. It's a start.",
            "mild_failure": "The cannon fires a gnome backwards. It hits the vicar's greenhouse. He's still smiling.",
            "failure": "The cannon backfires. You have gnome plaster in your hair for days.",
            "critical_failure": "You're still oiling the barrel when it goes off. You clear the bus shelter, the church and the county boundary, closely followed by a gnome. It's a very good flight, right up to the end.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
            "followup": {"event": "war_hostage", "in_days": 1},
            "failure_followup": {"event": "war_hostage", "in_days": 1},
            "deadly": "Oiled a gnome cannon from the wrong end",
        },
        {
            "label": "Tune the Mild Inconvenience Ray",
            "description": "It's a bit too mild. The engineers want it 'more'.",
            "conditions": {"flags": ["war_side_aliens"]},
            "critical_success": "The ray is tuned to perfection. Every kettle in the street takes an extra minute to boil. It's devastating. The aliens salute you.",
            "success": "The ray is a success. The street's toast takes slightly longer to pop. They're furious.",
            "mild_success": "The ray works. The bus is five minutes late, but it's always been five minutes late.",
            "mild_failure": "The ray hits the saucer's own kettle. The aliens wait a long time for tea.",
            "failure": "The ray goes wrong, and makes your own day take longer. You're in the loo for nearly an hour.",
            "critical_failure": "The ray hits the saucer's own engine. Everyone on the ship is now very slightly late for everything.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "-1"}},
            "followup": {"event": "war_hostage", "in_days": 1},
            "failure_followup": {"event": "war_hostage", "in_days": 1},
        },
        {
            "label": "Sell tickets to watch the fight",
            "key": "sell_tickets_to_the_escalation",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_pitch_show",
                            },
                        ],
                    },
                    "success": "You've sold ideas to five stern investors, so a queue of neighbours is easy. The snack van does very nicely.",
                },
            ],
            "description": "Folding chairs, a snack van, and a good view of the bus shelter.",
            "critical_success": "You sell out of tickets, snacks and a surprising amount of sunscreen. Both sides give you extra money. It's a festival of war, and you're the organiser.",
            "success": "You sell tickets at a fiver a head. The snack van does very nicely. You make a good profit, and a lot of enemies.",
            "mild_success": "Tickets go slowly. The snack van does better. It's a small profit.",
            "mild_failure": "You sell tickets, but the front row is full of gnomes, who don't pay.",
            "failure": "The cannon misfires into the audience. You have to refund everybody, and a hat.",
            "critical_failure": "The ray hits the ticket booth. It takes four hours to issue one ticket, and everyone gets very cross.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "followup": {"event": "war_hostage", "in_days": 1},
            "failure_followup": {"event": "war_hostage", "in_days": 1},
        },
        {
            "label": "Propose a limit on gnomes and rays",
            "description": "A sensible agreement. Both sides have to give up something.",
            "critical_success": "The limit is agreed. Both sides keep one gnome and one ray, and the rest go in a big, sad box. For the first time, there's a feeling of hope.",
            "success": "Both sides agree to a limit, in principle. It's signed on a napkin, and witnessed by a gnome.",
            "mild_success": "Both sides agree to 'consider' it. It's a small win, but it's yours.",
            "mild_failure": "Both sides agree there should be a limit, but only on the other side's weapons.",
            "failure": "Both sides think the limit is a trick. They arm themselves more, to be safe.",
            "critical_failure": "Both sides take your proposal as a threat. Each builds a second cannon, and a second ray.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "followup": {"event": "war_hostage", "in_days": 1},
            "failure_followup": {"event": "war_hostage", "in_days": 1},
        },
        {
            "label": "Let Pib supply both sides",
            "description": "He knows somebody who sells gnome ammunition.",
            "critical_failure": "Pib sells both sides your furniture.",
            "failure": "Both sides find out and agree on one thing: you.",
            "mild_failure": "Pib delivers two crates of rubber ducks and sends you the bill.",
            "mild_success": "Pib sells each side half a weapon. Nothing works, and you keep some of the money.",
            "success": "Both sides are armed with identical useless things, and very pleased. So is your wallet.",
            "critical_success": "Pib's goods are so dreadful that both sides spend the week returning them. Peaceful, and profitable.",
            "conditions": {
                "flags": ["demon_haunting"],
            },
            "checks": {
                "intelligence": 1,
            },
            "followup": {
                "event": "war_hostage",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "war_hostage",
                "in_days": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "money": "-M",
                "stress": "+M",
            },
        },
    ],
}
