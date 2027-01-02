# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_pet_goldfish_ambition [pets_and_animals/after_pet_goldfish_ambition.py]: take_it_to_the_seaside on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Goldfish Wants to See the Sea

EVENT = {
    "id": "pet_goldfish_ambition",
    "title": "The Goldfish Has a Dream",
    "description": (
        "You wake up to find {pet} has rearranged the fridge magnets "
        "into a message: 'I WANT TO SEE THE SEA'. Next to the magnets is "
        "a goldfish, in a bowl, on the kitchen counter, wearing a tiny "
        "captain's hat. You don't own a goldfish.\n\n"
        "The goldfish and {pet} seem to have discussed this."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Take it to the seaside",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "pet_seagull_mugging"}]},
                    "success": "You know about the gulls at this beach, so the goldfish stays under your hat until the coast is clear. It gazes at the waves for hours.",
                    "failure": "The gull with the scar over one eye recognises you. It takes the goldfish. {pet} won't speak to you for days.",
                }
            ],
            "description": "Road trip. Bowl on your lap.",
            "critical_success": "The goldfish sees the sea, cries one tiny tear and swims off to become the king of the ocean. Years later a dolphin delivers you a thank-you note.",
            "success": "A wonderful day at the beach. The goldfish stares at the waves for hours, happy. {pet} has an ice cream.",
            "mild_success": "You get there, but it rains the whole time. The goldfish is fine with it. Fish like wet.",
            "mild_failure": "The bowl sloshes all the way there. You arrive soaked and the goldfish is carsick.",
            "failure": "A seagull steals the goldfish at the beach. {pet} won't speak to you for days.",
            "critical_failure": "The goldfish jumps into the sea, gets washed back, and slaps you in the face. The whole beach sees.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-S", "money": "-S"},
        },
        {
            "label": "Buy it a bigger bowl",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_hot_tub"]},
                    "success": "You buy a bowl, then give it weekends in the hot tub, unheated. The goldfish believes this is the sea. Nobody corrects it.",
                    "failure": "Someone turns the hot tub on. You get the goldfish out in time, and both of them give you the same look.",
                }
            ],
            "description": "Bring the sea to the fish.",
            "critical_success": "You build an aquarium with a tiny sea, a lighthouse and a working wave machine. The goldfish is moved to tears. So is {pet}.",
            "success": "A nice big bowl with a shell and a little castle. The goldfish seems happy enough.",
            "mild_success": "The goldfish likes the bowl, but keeps staring out of the window towards the coast.",
            "mild_failure": "The goldfish looks at the new bowl and says, clearly, 'this isn't the sea'.",
            "failure": "The bowl cracks and floods the kitchen. {pet} and the goldfish give you the same look.",
            "critical_failure": "The goldfish refuses to enter the bowl and goes on hunger strike on the counter.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "-S"},
        },
        {
            "label": "Explain that it's a goldfish",
            "description": "Gently. Fish have feelings.",
            "critical_success": "The goldfish accepts its life with grace and becomes a wise little philosopher. {pet} is calmer too. Your house has never felt so peaceful.",
            "success": "The goldfish takes it well. It swims around thoughtfully and seems to find peace in the bowl.",
            "mild_success": "The goldfish accepts it, but sighs bubbles every time you walk past.",
            "mild_failure": "The goldfish is crushed. {pet} sides with the goldfish.",
            "failure": "The goldfish turns its back on you and refuses to look at you again.",
            "critical_failure": "The goldfish and {pet} run away together. They leave a note. It's a picture of the sea.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Pour it down the sink",
            "description": "All drains lead to the sea. Allegedly.",
            "critical_success": "Weeks later, the goldfish sends a postcard from the Atlantic. It's doing brilliantly and has a girlfriend.",
            "success": "You whisper 'good luck' and pull the plug. You choose to believe it made it.",
            "mild_success": "The goldfish goes down, then comes back up the next morning, waves, and goes down again.",
            "mild_failure": "The goldfish gets stuck in the pipe under the sink. A plumber has to be called. It's very awkward.",
            "failure": "{pet} watches you do it and never fully trusts you again.",
            "critical_failure": "The goldfish comes back up the toilet three days later, larger and angrier.",
            "checks": {"stress": -1},
            "money_lost": {"mild_failure": "-S"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
