# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_sponge_challenger [village_fete/sponge_challenger.py]: bake_it_from_scratch on a win (in 2 days)
# --- End of story links ---

# The Victoria Sponge Class

EVENT = {
    "id": "fete_sponge_entry",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Victoria Sponge Class",
    "description": "Entries for the Victoria sponge close in an hour, and yours is still only an idea. The cake tent smells of jam and quiet ambition.",
    "options": [
        {
            "label": "Bake it from scratch",
            "description": "Eggs, butter, panic.",
            "critical_success": "It rises like a cathedral. First prize, and a hush falls over the tent.",
            "success": "A proper sponge with a proper rise. You take the blue rosette.",
            "mild_success": "It's a bit lopsided but the jam is excellent: third place and a rosette.",
            "mild_failure": "It sinks in the middle. You fill the hole with strawberries and nobody is fooled.",
            "failure": "You use salt for sugar. A judge asks for water.",
            "critical_failure": "The oven, the tea towel and your eyebrows all suffer. There is no sponge.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1, "stress": -1},
            "text_variants": [
                {
                    "conditions": {"experiences": ["master_baker"]},
                    "success": "Your hands remember their sourdough days. A proper sponge, a proper rise, a blue rosette.",
                    "failure": "You've baked far harder things than this, which makes using salt for sugar all the worse.",
                }
            ],
        },
        {
            "label": "Borrow a shop one and rough it up",
            "description": "Who's to know?",
            "critical_success": "It wins outright. You accept the rosette with the face of someone who churned their own butter.",
            "success": "A rosette! You've never whisked so little for so much.",
            "mild_success": "Highly commended, though a judge looks at you for a long time.",
            "mild_failure": "A bit of the packet is baked onto the side. You pretend it's a decorative choice.",
            "failure": "The woman from the shop is judging. She knows her own work.",
            "critical_failure": "Your deception is read out over the tannoy, twice, with the barcode.",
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
