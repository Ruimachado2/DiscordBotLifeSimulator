# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wolf_cure [werewolf/silver_lining.py]: any option except embrace_the_wolf on a win (in 8 to 20 days)
# --- End of story links ---

# A while after the cure: the woodland pack hasn't forgotten you.

EVENT = {
    "id": "wolf_cure_pack_card",
    "once": True,
    "conditions": {"form": "human"},
    "after": [
        {
            "event": "wolf_cure",
            "option": "book_madame_zelda_s_cure",
            "outcome": "win",
            "in_days": [8, 20],
        },
        {
            "event": "wolf_cure",
            "option": "find_a_scientific_cure",
            "outcome": "win",
            "in_days": [8, 20],
        },
        {"event": "wolf_cure", "option": "ask_your_vet", "outcome": "win", "in_days": [8, 20]},
    ],
    "title": "The Pack Sends a Card",
    "description": "A muddy envelope arrives on the night of a full moon. Inside: 'WE HEARD. There's still a place for you at the picnic. You needn't be hairy.' It is signed with twelve paw prints and one Pomeranian.",
    "options": [
        {
            "label": "Go along as a human",
            "description": "Take a plate. Still no silver.",
            "critical_success": "They treat you like family. You run with them as far as your knees allow and get carried the rest.",
            "success": "A warm night of scotch eggs and very hairy hugs.",
            "mild_success": "It's lovely, but they keep sniffing you sadly.",
            "mild_failure": "You can't keep up and spend the evening guarding the blankets.",
            "failure": "Someone forgets you're human and nips. Only your feelings are hurt.",
            "critical_failure": "They play fetch with you as the stick.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Howl from the back garden",
            "description": "For old times' sake.",
            "critical_success": "From the woods, twelve voices answer. You stand in your slippers, perfectly happy.",
            "success": "A decent howl. Something howls back and you go to bed smiling.",
            "mild_success": "It comes out as a sort of yodel. They answer politely.",
            "mild_failure": "Only next door answers.",
            "failure": "You strain your throat and can't speak for two days.",
            "critical_failure": "The council howls back, by letter.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Send a hamper",
            "description": "Sausages, mostly.",
            "critical_success": "They name the clearing after you. A thank-you stick arrives, a very fine one.",
            "success": "A thank-you card with more paw prints. You're on the list for life.",
            "mild_success": "They eat the hamper, basket and all, and say it was lovely.",
            "mild_failure": "The sausages were vegetarian. There is a meeting about it.",
            "failure": "It goes to the wrong woods. Different wolves. Now they know your address.",
            "critical_failure": "The hamper contained the silver tongs.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
        {
            "label": "Put it on the mantelpiece",
            "description": "That part of your life is over.",
            "critical_success": "You look at it now and then and feel lucky twice over: to have been one of them, and to have clean carpets.",
            "success": "A quiet full moon with a book. The card stays up all year.",
            "mild_success": "You keep scratching your ear for no reason.",
            "mild_failure": "You pace all night anyway.",
            "failure": "They turn up to ask if you got it.",
            "critical_failure": "You miss them so much you sleep in the dog bed aisle, as a civilian.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
