# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_sponge_challenger [village_fete/sponge_challenger.py]: bake_it_from_scratch on a win (in 2 days)
# --- End of story links ---

# The Victoria Sponge Class

EVENT = {
    "id": "fete_sponge_entry",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Victoria Sponge Class",
    "description": "Entries for the Victoria sponge close in an hour, and yours is still only an idea. The cake tent smells of jam, and everyone secretly wants to win.",
    "options": [
        {
            "label": "Bake it from scratch",
            "description": "Eggs, butter, panic.",
            "critical_success": "It rises very high and perfect. First prize, and the whole tent goes quiet.",
            "success": "A real sponge that rises well. You take the blue rosette.",
            "mild_success": "It's a bit lopsided but the jam is excellent: third place and a rosette.",
            "mild_failure": "It sinks in the middle. You fill the hole with strawberries and nobody is fooled.",
            "failure": "You use salt for sugar. A judge asks for water.",
            "critical_failure": "The oven, the tea towel and your eyebrows all suffer. There is no sponge.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1, "stress": -1},
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "Your hands remember your sourdough days. A real sponge that rises well, and a blue rosette.",
                    "failure": "You've baked much harder things than this, so using salt for sugar is even more embarrassing.",
                }
            ],
        },
        {
            "label": "Make a shop cake look homemade",
            "key": "borrow_a_shop_one_and_rough_it_up",
            "description": "Who's to know?",
            "critical_success": "It wins first place. You accept the rosette, looking like someone who makes their own butter.",
            "success": "A rosette! You've never done so little baking and won so much.",
            "mild_success": "Highly commended, though a judge looks at you for a long time.",
            "mild_failure": "A bit of the packet is baked onto the side. You pretend it's a decorative choice.",
            "failure": "The woman from the shop is judging. She knows her own work.",
            "critical_failure": "Your trick is read out over the loudspeaker, twice, with the barcode.",
            "effects": {"money": "-XS", "happiness": "+S"},
            "checks": {"social": 1},
            "failure_sets": {"flags": ["mood_humiliated"], "rep": {"neighbours": "-1"}},
        },
        {
            "label": "Just admire the others",
            "description": "Know your limits and eat a slice.",
            "critical_success": "A baker is so touched by your praise that she hands you her secret recipe, sealed with jam.",
            "success": "You taste your way round the tent. A very good use of an afternoon.",
            "mild_success": "You get one free sample and a look when you go back for another.",
            "mild_failure": "You lean on the trestle table and several sponges slide a few inches.",
            "failure": "You praise the winner to the runner-up, who turns out to hold grudges.",
            "critical_failure": "You sit on the bench where the entries for the afternoon class were cooling.",
            "effects": {"happiness": "+S"},
            "checks": {"social": 1},
            "difficulty": "easy",
        },
    ],
}
