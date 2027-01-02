# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pet_squeaky_sequel [pets_and_animals/squeaky_sequel.py]: make_it_famous on a big win (in 6 to 16 days), if its conditions hold
# --- End of story links ---

# The Vet Bill

EVENT = {
    "id": "pet_vet_bill",
    "conditions": {"pets": {"min": 1}},
    "title": "The Vet Bill",
    "description": (
        "{pet} has eaten something it shouldn't have. Specifically, "
        "your house keys, a sock and what appears to be a small rubber duck.\n\n"
        "It seems perfectly happy about this. It is squeaking slightly "
        "when it walks."
    ),
    "options": [
        {
            "label": "Rush to the emergency vet",
            "description": "Whatever it costs.",
            "critical_success": "{pet} is home by teatime with the keys, the sock and the duck returned in a tidy little bag. The vet frames the X-ray for the waiting room.",
            "success": "The vet retrieves everything and hands you the duck in a little bag. {pet} is fine and completely unrepentant.",
            "mild_success": "{pet} is fine, but the vet only finds the keys and the sock. The duck is 'expected to make its own way out'. It squeaks occasionally.",
            "mild_failure": "{pet} is fine, but the bill has an extra charge for 'unusual objects'. You pay it without really thinking.",
            "failure": "The bill is enormous. The vet keeps the duck to show everyone.",
            "critical_failure": "The vet removes the duck, then {pet} eats the vet's stethoscope in the waiting room. You pay for both and walk home very carefully.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-M", "stress": "-M"},
        },
        {
            "label": "Wait and see",
            "description": "Nature will take its course.",
            "critical_success": "Everything comes out overnight: the keys, the sock, the duck and a coin you lost years ago. {pet} looks extremely pleased with itself.",
            "success": "Nature takes its course in the garden two days later. You get your keys back. You buy new keys.",
            "mild_success": "The keys and the sock turn up. The duck stays in. {pet} squeaks a little when sitting down, but seems perfectly happy.",
            "mild_failure": "{pet} recovers, but feels so let down by your lack of concern that it moves in with the neighbours. At least it visits on Sundays.",
            "failure": "{pet}, offended by your lack of concern, moves in with the neighbours. It waves at you through their window.",
            "critical_failure": "{pet} packs up its bed and moves in with the vet, who apparently cared more all along. You get a postcard. It squeaks.",
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"success": "-XS"},
            "effects": {"stress": "-S", "happiness": "+XS"},
            "failure_effects": {"happiness": "-L", "stress": "+S"},
            "failure_sets": {"pets": "-1"},
        },
        {
            "label": "Pet insurance claim",
            "description": "Finally, the paperwork pays off.",
            "critical_success": "The insurance company pays in full and adds a bonus for 'most unusual claim of the year'. It comes with a little trophy shaped like a rubber duck.",
            "success": "The insurance pays out in full. You frame the letter.",
            "mild_success": "The claim is approved, but only for the sock. They say the keys and the duck were inside before you bought the insurance. You get a small cheque.",
            "mild_failure": "The claim is refused for being sent a day late. You pay the bill yourself and are given a free pen to say sorry.",
            "failure": "The insurance does not cover 'ducks, real or rubber'. You read the small writing. It really does say that.",
            "money_lost": {"critical_failure": -90},
            "critical_failure": "The insurance company refuses the claim, cancels your insurance and charges you a fee for the trouble. The letter has a little duck on it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "+XS"},
            "failure_effects": {"money": "-M", "stress": "+S"},
        },
        {
            "label": "Make it famous",
            "description": "The squeaking pet. The internet will love it.",
            "critical_success": "{pet} is famous all over the world. A pet food company pays the vet bill and makes a range of squeaky toys named after {pet}. You need a bigger cupboard.",
            "success": "'Squeaky' gets a million views. A pet food brand pays for the vet bill and a lifetime supply of treats.",
            "mild_success": "The video does well and a sponsor covers the vet bill, as long as {pet} wears their branded hat in every post. {pet} does not love the hat.",
            "mild_failure": "The video gets a few thousand views and a lot of strangers' opinions. The vet bill still arrives, with a note saying 'saw you online'.",
            "failure": "The comments are full of people calling the vet for you. The vet arrives. The bill includes a call-out fee.",
            "money_lost": {"critical_failure": -160},
            "critical_failure_effects": {"stress": 25},
            "critical_failure": "The video goes viral for all the wrong reasons. An animal welfare officer turns up, then the vet, then a film crew. Everyone sends a bill.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "social": "+M"},
            "failure_effects": {"money": "-M", "social": "-S"},
            "sets": {"flags": ["mood_viral"]},
        },
    ],
}
