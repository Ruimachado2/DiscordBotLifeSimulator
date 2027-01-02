# The Salt-for-Sugar Swap

EVENT = {
    "id": "food_salt_for_sugar",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Salt-for-Sugar Swap",
    "description": (
        "You baked a cake for the office, the club, or just the day. It "
        "looks lovely. It smells fine. The first slice is eaten in total "
        "silence, followed by the sound of a cough.\n\n"
        "You have a horrible feeling you know what you put in it, and it "
        "was in a pot marked 'sugar'."
    ),
    "options": [
        {
            "label": "Confess immediately",
            "conduct": "honest",
            "description": "Admit it's your cake. Admit it's salty.",
            "critical_success": "Everyone laughs so hard that someone starts a 'worst bake' league, and you are crowned its first champion with a tea towel.",
            "success": "You admit it. The room laughs and everyone eats biscuits instead. You are a hero of honesty.",
            "mild_success": "People are kind about it, though three of them drink all of the water.",
            "mild_failure": "You confess, but a few of the slices are already gone. A lot of people hold their stomachs.",
            "failure": "Your confession is met with a polite silence, and the cake sits there on its stand like a sign.",
            "critical_failure": "The confession makes it clear that you added a full cup. A colleague puts the cake in a bag to 'study it'.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "The confession makes it clear that you added a full cup. Someone puts the cake in a bag to 'study it'.",
                },
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "A master baker, salting a sponge. The room laughs for some time, eats biscuits and likes you far more for it.",
                    "failure": "'But you're a MASTER BAKER,' says someone, and the cake sits there on its stand like an accusation.",
                },
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
        },
        {
            "label": "Say it's meant to be salty",
            "key": "say_it_s_a_savoury_cake",
            "description": "Nobody can prove otherwise.",
            "critical_success": "Someone says it's 'rather daring' and asks for the recipe. By Friday a trendy bakery has copied it.",
            "success": "You say it's a salted-caramel experiment. They nod and give it a second chance, with cheese.",
            "mild_success": "The cake is declared 'interesting'. You get several polite nods and about half a slice of success.",
            "mild_failure": "Someone asks what herbs are in it. You say 'a few' and they never ask again.",
            "failure": "A colleague who actually bakes takes one bite and sighs. You are caught, and everyone knows.",
            "critical_failure": "The boss insists you bring the cake to the board meeting as an example of creativity. They taste it. The boss is not smiling.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Someone insists you bring the cake to the village show as an example of creativity. The judge tastes it. The judge is not smiling.",
                    "failure": "Someone who actually bakes takes one bite and sighs. You are caught, and everyone knows.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "stress": "+XS"},
            "critical_failure_effects": {"social": -25},
        },
        {
            "label": "Rescue it with icing",
            "description": "A lot of icing. A truly industrial amount.",
            "critical_success": "The icing is so sweet and thick that it balances the salt perfectly. People ask for seconds, and nobody knows why.",
            "success": "You pile on the buttercream. The cake is a bit odd but pleasantly so, like a posh pretzel.",
            "mild_success": "The icing helps a little. You get a sort of sweet-salty cake that divides the room, in a friendly way.",
            "mild_failure": "The icing slides off in the warm room and takes the best of the cake with it.",
            "failure": "The cake is now salty and sickly. People eat it out of a sense of duty and look pained.",
            "critical_failure": "The icing is made with the same pot. You have made the cake twice as salty, and have the frosting to prove it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
        },
        {
            "label": "Bin it and buy one",
            "description": "Shop-bought. Nobody needs to know.",
            "critical_success": "You find a half-price cake that looks just like yours but better. You are praised for your 'best bake yet'.",
            "success": "You swap it for a shop cake in the shop's own box and say you got up early. It works a treat.",
            "mild_success": "The shop cake is fine, though a colleague spots the price sticker and says nothing, very loudly.",
            "mild_failure": "You buy a cake, but it's the wrong flavour for the occasion. Nobody can quite say why.",
            "failure": "You are caught carrying the shop box into the building. A person says 'oh' in a way that means 'Oh'.",
            "critical_failure": "Someone finds the original in the bin and shows it round the office. It has a very clear salt crust.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Someone finds the original in the bin and shows it to everyone. It has a very clear salt crust.",
                    "mild_success": "The shop cake is fine, though someone spots the price sticker and says nothing, very loudly.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
    ],
}
