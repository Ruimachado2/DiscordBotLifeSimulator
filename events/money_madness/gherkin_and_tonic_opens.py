# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_pickle_crowdfund [money_madness/pickle_crowdfund.py]: any option except pretend_you_didn_t_see_it on a win (in 8 to 16 days)
# --- End of story links ---

# Follows helping cousin Trevor's crowdfunding: the pickle shop opens.

EVENT = {
    "id": "money_gherkin_and_tonic",
    "title": "Gherkin & Tonic: Grand Opening",
    "description": "Trevor has done it. His pickle shop, Gherkin & Tonic, is open, a gherkin in a bow tie is painted over the door, and there's a queue of two. He is cutting the ribbon with pickle tongs, and he wants you, the first person who believed in him, to say a few words.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "money_pickle_crowdfund",
            "option": "back_it_with_a_fiver",
            "outcome": "win",
            "in_days": [8, 16],
        },
        {
            "event": "money_pickle_crowdfund",
            "option": "share_it_with_everyone_you_know",
            "outcome": "win",
            "in_days": [8, 16],
        },
        {
            "event": "money_pickle_crowdfund",
            "option": "give_him_business_advice",
            "outcome": "win",
            "in_days": [8, 16],
        },
    ],
    "options": [
        {
            "label": "Give an exciting speech",
            "key": "make_a_rousing_speech",
            "description": "Enjoy your big moment.",
            "critical_success": "The queue of two becomes a queue of two hundred. Trevor makes you a partner on a napkin and pays your first share there and then.",
            "success": "Your speech gets a cheer and Trevor gives you a hamper and a cut of the day's takings.",
            "mild_success": "A short speech, a polite clap, a free gherkin.",
            "mild_failure": "You say 'pickle' so many times it stops meaning anything.",
            "failure": "You knock the ceremonial jar off its stand. The smell settles in for the afternoon.",
            "critical_failure": "You mention Trevor's first business, the one with the snails. The health inspector was in the queue.",
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"social": "-M"},
            "checks": {"social": 1},
        },
        {
            "label": "Work the first shift",
            "description": "He can't afford anyone else.",
            "critical_success": "You invent the pickle toastie at about half past two. It's a sensation and Trevor shares the takings handsomely.",
            "success": "A busy day, smelling of vinegar. Trevor pays you in cash and onions.",
            "mild_success": "You sell a few jars and smell of dill until Tuesday.",
            "mild_failure": "You give everyone the wrong change in the customer's favour.",
            "failure": "You can't close the lids tightly. Every customer's bag is dripping when they leave.",
            "critical_failure": "You cut your hand, then put it in the vinegar.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+XS"},
            "checks": {"fitness": 1},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Taste the signature pickle",
            "description": "Someone has to be first.",
            "critical_success": "It's the best thing you've ever eaten. You feel ten years younger and pleasantly crunchy.",
            "success": "Sharp, sweet, magnificent. You buy three jars and mean it.",
            "mild_success": "It's fine. You make the right noises.",
            "mild_failure": "Your face does something that two customers see, and they leave.",
            "failure": "It is not a pickle. Trevor isn't sure what it is.",
            "critical_failure": "You're carried out, green, past the queue. Both of them.",
            "effects": {"health": "+M", "happiness": "+S"},
            "failure_effects": {"health": -20},
        },
        {
            "label": "Ask for your cut",
            "description": "You believed in him first. You deserve something.",
            "critical_success": "Trevor happily pays you your share from his very first day's money. He is doing better than you thought.",
            "success": "He gives it to you, a bit hurt, and adds a jar.",
            "mild_success": "He gives you half, and writes on a jar label that he owes you the rest.",
            "mild_failure": "He offers to pay you in pickles, counted at the full shop price.",
            "failure": "He cries into the pickle barrel in front of the whole queue.",
            "critical_failure": "Your aunt hears about it before you've got home. So does everybody's aunt.",
            "effects": {"money": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
    ],
}
