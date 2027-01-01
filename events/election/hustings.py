# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_leaflet_war [election/leaflet_war.py]: any option (next day)
# Always books:
#   election_scandal [election/scandal.py]: any option (next day)
# --- End of story links ---

# Running for the Council, part four (after election_leaflet_war): the
# hustings debate against the goat. The slogan and the endorsement unlock
# easier options. Leads to election_scandal.

EVENT = {
    "id": "election_hustings",
    "title": "The Hustings",
    "description": (
        "The great debate. The village hall is packed: forty chairs, sixty people and "
        "one goat at its own lectern. The chair of the debate is the vicar, who has "
        "brought a bell and is not afraid to use it.\n\n"
        "First question, from a woman at the back: 'What are you going to do about the "
        "potholes?' The goat has already answered by eating the question card."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Talk about the potholes",
            "description": "Facts. Figures. A map with circles on it.",
            "critical_success": "You name every pothole in town, by street and depth. The hall gives you a standing ovation. The goat looks at its hooves.",
            "success": "A clear, sensible plan for the potholes. People nod. Someone at the back says 'finally'.",
            "mild_success": "Your plan is good, but your map is upside down. People get the gist.",
            "mild_failure": "You talk about potholes for forty minutes. The vicar rings the bell three times. People drift off.",
            "failure": "You can't remember a single pothole. A man stands up and lists six. He gets the applause.",
            "critical_failure": "You fall into a pothole on the way to the lectern. It was inside the hall. Nobody knew it was there either.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
            "followup": {"event": "election_scandal", "in_days": 1},
            "failure_followup": {"event": "election_scandal", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "time_reginald_at_large"}]},
                    "success": "You quote your Victorian lodger on potholes. 'A disgrace to the Empire,' you thunder, and the hall rises.",
                    "failure": "All you can remember is Sir Reginald's view on hats, so you give it. At length.",
                },
            ],
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Debate the goat head-on",
            "description": "Look it in its strange sideways eyes and ask it hard questions.",
            "critical_success": "'Councillor, what have you done in forty-one years?' The goat stares. Then it walks out. The hall erupts. The council quietly takes note.",
            "success": "You ask the goat about its record. The goat bleats. It doesn't sound convincing. You win the debate.",
            "mild_success": "You score some points. The goat scores some too, mainly by being adorable.",
            "mild_failure": "You ask the goat a hard question. It just looks at you. The silence goes on far too long. You blink first.",
            "failure": "You call the goat 'a jumped-up lawnmower' and the microphone is still on. The front row gasps.",
            "critical_failure": "You lose your temper and bleat back at the goat. It's on video. It's everywhere by morning.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": 20},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"flags": ["election_scandal"]},
            "followup": {"event": "election_scandal", "in_days": 1},
            "failure_followup": {"event": "election_scandal", "in_days": 1},
            "critical_failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_laid_off",
                            },
                        ],
                    },
                    "success": "You've had a goat after your job before and you know their tricks. You never break eye contact, and the hall gives it to you.",
                    "mild_success": "You remember Bartleby and keep your notes well out of reach.",
                    "failure": "You have a flashback to Bartleby in his tiny tie and shout 'not again'. The microphone is on.",
                },
            ],
        },
        {
            "label": "Lead the hall in your slogan",
            "description": "They know the words. Get them chanting.",
            "conditions": {"flags": ["election_slogan"]},
            "critical_success": "The whole hall chants your slogan. The vicar joins in. The goat, unsettled, eats its own lectern.",
            "success": "Half the hall chants your slogan back at you. It's a good sound. The goat's supporters look worried.",
            "mild_success": "A few people join in. Then a few more. It's not a roar, but it's a rumble.",
            "mild_failure": "Nobody joins in. You finish the slogan alone, quite loudly.",
            "failure": "The goat's supporters start a louder chant: 'BRAM-BLE!' You are drowned out.",
            "critical_failure": "You forget your own slogan halfway through and shout the goat's name instead. It gets the biggest cheer of the night.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "election_scandal", "in_days": 1},
            "failure_followup": {"event": "election_scandal", "in_days": 1},
        },
        {
            "label": "Let your backers speak for you",
            "description": "They endorsed you. Now they can prove it.",
            "conditions": {"flags": ["election_endorsed"]},
            "critical_success": "Your backers speak so well that the vicar puts the bell away. Even the goat's mother looks persuaded.",
            "success": "Your backers stand up one by one and say nice things. You sit there trying to look modest. It works.",
            "mild_success": "Your backers speak. One goes on a bit about her bunions, but the rest is lovely.",
            "mild_failure": "Your backers start arguing among themselves about who gets to speak first. The hall watches with interest.",
            "failure": "Your star backer stands up, forgets your name and sits back down.",
            "critical_failure": "Your backer stands up and says 'Honestly, the goat's not that bad', to huge applause.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "election_scandal", "in_days": 1},
            "failure_followup": {"event": "election_scandal", "in_days": 1},
        },
        {
            "label": "Bring free cake",
            "description": "Nobody boos with their mouth full.",
            "critical_success": "Your Victoria sponge is so good the hall forgets the debate. People leave saying 'that one, with the cake'.",
            "success": "The cake goes down well. So do you, by association.",
            "mild_success": "The cake is fine. People take a slice and listen politely, chewing.",
            "mild_failure": "The goat gets to the cake first. It's a short-lived bribe.",
            "failure": "Someone calls it bribery. The vicar rings the bell at you and confiscates the cake.",
            "critical_failure": "The goat eats the cake, the plate and the tablecloth, and is sick on the front row. Somehow it's your fault.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "followup": {"event": "election_scandal", "in_days": 1},
            "failure_followup": {"event": "election_scandal", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_sponge_entry",
                                "option": "bake_it_from_scratch",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It's your own sponge, the rosette sort. The goat has nothing like it. So do you go down well, by association.",
                    "failure": "It's your own sponge, so they can't call it shop-bought. They call it bribery instead, and the vicar confiscates it.",
                }
            ],
        },
        {
            "label": "Answer questions before they're asked",
            "description": "You can hear them coming.",
            "critical_failure": "You answer what the vicar is really thinking, out loud. The hall gasps.",
            "failure": "Sixty minds at once. You reply to the goat.",
            "mild_failure": "You answer the wrong person's question and look very odd.",
            "mild_success": "You get ahead of a couple of awkward ones.",
            "success": "Every answer arrives just as the question does. They think you're brilliant.",
            "critical_success": "You tell the hall exactly what it has been longing to hear. There are tears.",
            "conditions": {
                "flags": ["mut_telepathy"],
            },
            "difficulty": "easy",
            "checks": {
                "intelligence": 1,
            },
            "failure_sets": {
                "flags": ["election_scandal"],
            },
            "followup": {
                "event": "election_scandal",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "election_scandal",
                "in_days": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "social": "-M",
            },
        },
        {
            "label": "Stand up and say what the walls told you",
            "description": "You've gone quite mad. So far it's polling well.",
            "critical_failure": "You bite the lectern. Even the goat looks worried.",
            "failure": "You address the ceiling for an hour.",
            "mild_failure": "They're not sure, but they remember you.",
            "mild_success": "Several people say it's the first honest speech in years.",
            "success": "The hall rises. Your chair manifesto is a sensation.",
            "critical_success": "A landslide of enthusiasm. It's worrying how well you're doing.",
            "conditions": {
                "flags": ["gone_mad"],
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "followup": {
                "event": "election_scandal",
                "in_days": 1,
            },
            "failure_followup": {
                "event": "election_scandal",
                "in_days": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
