# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_whispering_drain [supernatural/after_super_whispering_drain.py]: ask_it_to_be_a_bit_quieter_at_night on a loss (in 2 to 8 days)
#   after_super_whispering_drain_well [supernatural/after_super_whispering_drain_well.py]: ask_it_to_be_a_bit_quieter_at_night on a win (in 2 to 8 days)
# --- End of story links ---

# The drain gives unsolicited life advice

EVENT = {
    "id": "super_whispering_drain",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Drain Has Thoughts",
    "description": (
        "The kitchen sink gurgles every time you do the washing up, and lately the "
        "gurgle has had words in it. Nothing sinister. Mostly it says things like "
        "'you could be firmer with your neighbours' and 'that jumper is a bold choice'.\n\n"
        "You've started to wonder whether the drain is right about the jumper."
    ),
    "options": [
        {
            "label": "Ask the drain for advice",
            "text_variants": [
                {
                    "conditions": {"flags": ["rival_landlord"], "cast": {"rival": "met"}},
                    "success": "'About {rival},' says the drain. 'Keep every receipt.' You do, and you feel much better about your landlord.",
                    "failure": "'Pay {rival} in sandwiches,' says the drain. Your landlord accepts them, and adds a sandwich fee.",
                },
            ],
            "description": "It seems to know a lot, for a hole.",
            "critical_success": "The drain gives you a surprisingly wise answer about something that was bothering you for ages. You feel lighter, and the pipes sound quite pleased.",
            "success": "The advice is oddly good. You act on it and things go better than they would have done.",
            "mild_success": "The drain says 'it'll all work out in the wash'. It's not very clear, but it's quite comforting.",
            "mild_failure": "The drain gives you three contradictory answers and a very long gurgle. You choose the middle one.",
            "failure": "The advice is terrible, and it's about sandwiches. You act on it anyway and regret the pickle.",
            "critical_failure": "The drain tells you something you didn't need to know about a friend. You can't unhear it, and the washing up is very awkward.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Pour in drain cleaner",
            "description": "A firm tone, a bottle and a lot of fumes.",
            "critical_success": "The gurgling stops. The sink is now spotless and drains faster than ever, and you feel a little guilty and very clean.",
            "success": "The sink goes quiet at last and the water runs clear. You miss the company for about a day.",
            "mild_success": "The drain goes quiet for the evening. It's back again the next morning, offended and a bit sarcastic.",
            "mild_failure": "The cleaner fizzes, and the drain says 'rude' in a very small voice. You use a lot of bleach to feel better.",
            "failure": "The drain burps up half the cleaner and a long, damp sigh. You're left to mop up in the dark.",
            "critical_failure": "The drain spits the cleaner right back at you, and the voice says 'that's the last time I help you with your jumper'.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "health": "-XS"},
        },
        {
            "label": "Ask it to be a bit quieter at night",
            "description": "Compromise. You both live here, after all.",
            "critical_success": "The drain agrees, and even takes requests. It hums you a lullaby on warm nights, and you sleep better than you have in years.",
            "success": "The drain agrees to keep it down after ten. It still mutters a little, but it respects the rule.",
            "mild_success": "It's quieter, although you swear it whispers 'I heard that' from time to time.",
            "mild_failure": "The drain agrees and then gurgles 'fine' with enormous bitterness every hour on the hour.",
            "failure": "The drain takes offence and gets louder. It's up all night, sighing and muttering like an old uncle.",
            "critical_failure": "The drain gives a long speech about its feelings at three in the morning. You listen to all of it, and it has some good points.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+XS"},
        },
        {
            "label": "Change your jumper",
            "description": "It might have a point.",
            "critical_success": "You pick a lovely jumper and the drain gives a respectful gurgle. You get three compliments before lunch and feel great.",
            "success": "The new jumper goes down well, and even the drain says 'much better'. You feel a bit better, too.",
            "mild_success": "It's a slight improvement, and the drain says 'a start'. Not exactly high praise.",
            "mild_failure": "The drain doesn't like the second jumper either. It's very quiet, which is worse.",
            "failure": "You try on five jumpers and the drain says 'no' to each. You wear the first one anyway, just to annoy it.",
            "critical_failure": "The drain loves the worst jumper you own. You are now stuck with it, and the whole street knows.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "critical_failure_effects": {"social": -20, "happiness": -15},
        },
        {
            "label": "Croak down it",
            "description": "You still remember how.",
            "critical_success": "Something croaks back with the whereabouts of a lost ring. You find it and sell it for a small fortune.",
            "success": "An old pond friend lives down there. You have a lovely catch-up.",
            "mild_success": "You get a polite croak and no more.",
            "mild_failure": "Your accent has slipped. It pretends not to understand.",
            "failure": "You croak something rude by accident.",
            "critical_failure": "You can't stop croaking until teatime, including on the phone.",
            "conditions": {
                "flags": ["was_frog"],
            },
            "checks": {
                "happiness": 1,
            },
            "critical_success_effects": {"money": 300},
            "effects": {
                "happiness": "+M",
                "money": "+XS",
            },
        },
    ],
}
