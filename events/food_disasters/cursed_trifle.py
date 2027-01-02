# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_second_trifle [food_disasters/second_trifle.py]: follow_it_exactly on a win (in 8 to 20 days)
# --- End of story links ---

# Great-Aunt Mildred's Trifle

EVENT = {
    "id": "food_cursed_trifle",
    "once": True,
    "title": "Great-Aunt Mildred's Trifle",
    "description": (
        "Clearing out the attic, you find Great-Aunt Mildred's trifle recipe, "
        'written in purple ink on an envelope marked "DO NOT MAKE". '
        'Step four says "Add custard while chanting."\n\n'
        "You have a family gathering tomorrow and absolutely nothing to bring."
    ),
    "options": [
        {
            "label": "Follow it exactly",
            "description": "Chanting and all. Respect tradition.",
            "critical_success": "The trifle glows, hums along with you and makes everyone who eats it remember their happiest day. Great-Aunt Mildred's portrait on the stairs is seen to wink.",
            "success": "The trifle glows faintly and tastes like a warm hug from someone who loves you. The whole family cries. Aunt Pam asks for the recipe. You say no.",
            "mild_success": "The family love the trifle, but your voice is stuck in the chanting tune for a week. You order coffee by singing like a monk.",
            "mild_failure": "The custard sets with a faint face in it that frowns at everyone. The trifle tastes lovely, but nobody can bring themselves to eat it.",
            "failure": "The moment the custard goes in, it starts raining frogs. Only indoors. Only on you. The frogs seem as confused as everyone else.",
            "critical_failure": "You mispronounce one word of the chant. It rains frogs, then toads, then a single confused newt that now follows you everywhere. The trifle is gone.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Skip the chanting",
            "description": "How important can one step be?",
            "critical_success": "Without the chanting it's the best trifle in three generations. You realise Mildred was a genius, but mainly at drama.",
            "success": "It's just a perfectly normal, delicious trifle. Turns out the chanting was Mildred being dramatic.",
            "mild_success": "The trifle is fine, if a bit wobbly. It sighs once when you cut into it, but nobody else seems to notice.",
            "mild_failure": "The trifle tastes fine, but the custard hums the chant under its breath all through dinner. Everyone pretends not to hear it.",
            "failure": "The trifle is fine, but every spoon you own now hums the chant on its own. Forever. Including at funerals.",
            "critical_failure": "The trifle is fine, but every spoon, fork and kettle in the house now chants loudly on the hour. The neighbours have formed a rival choir.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Improve the recipe",
            "description": "Add a modern twist. Maybe chilli.",
            "critical_success": "Your chilli trifle is a revelation. Mildred's ghost appears, takes a spoonful and writes 'MAKE THIS' on the envelope in fresh purple ink.",
            "success": "Your bold reinvention wins over the family. Somewhere, you're fairly sure, Mildred is clapping.",
            "mild_success": "The family love it, though Uncle Tony has to lie down after the chilli. Mildred's ghost appears briefly to say 'acceptable' and leaves.",
            "mild_failure": "The chilli and the custard don't so much combine as negotiate. The family take polite spoonfuls and hide the rest under napkins.",
            "failure": "Mildred's ghost appears in the kitchen, tastes it, and says \"No.\" She then haunts your oven, which now only heats up to 'disappointed'.",
            "critical_failure": "Mildred's ghost appears, tastes it and moves in for good. Everything you cook is now critiqued, and your fridge whispers 'no' whenever you open it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M", "social": "+S"},
        },
        {
            "label": "Buy one and lie",
            "conduct": "shifty",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "food_salt_for_sugar"}]},
                    "success": "After the salt cake, nobody expected you to manage anything this edible. 'Family recipe,' you say, and they are so relieved.",
                    "failure": "Grandad finds the price sticker. 'Still,' he says, 'better than your salt cake.'",
                }
            ],
            "description": "Peel off the supermarket label. Nobody will know.",
            "critical_success": "Everyone raves. An uncle declares it better than Mildred's, and a cousin asks you to make one for their wedding. You'll need to find a bigger supermarket.",
            "success": "Everyone compliments your 'family recipe'. You accept with a modest smile. Your secret is safe.",
            "mild_success": "Everyone believes you, but Aunt Pam asks for the recipe. You spend the evening making one up and accidentally promise to bring it next year too.",
            "mild_failure": "Nobody spots the label, but the trifle is still frozen in the middle. You call it 'a semifreddo'. Nobody believes you know that word.",
            "failure": "Your cousin finds the price sticker stuck to the bottom of the bowl and reads it out loud. Slowly. To everyone.",
            "critical_failure": "The lid plays the supermarket jingle when you open it. An uncle sings along. Everyone sings along. You are never asked to bring pudding again.",
            "checks": {"social": 1, "money": 1},
            "effects": {"social": "+M", "stress": "-S", "money": "-XS"},
        },
    ],
}
