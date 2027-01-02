# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_raccoon_car [pets_and_animals/raccoon_in_the_car.py]: any option (in 10 days)
# --- End of story links ---

# The Raccoon Returns
# Follow-up to The Lodger in the Back Seat.

EVENT = {
    "id": "pet_raccoon_returns",
    "followup_only": True,
    "once": True,
    "title": "The Raccoon Returns",
    "description": (
        'Remember the raccoon from your car? It has brought its whole family, a small marching band and a hand-painted banner that reads "RACCOON RIGHTS NOW".\n\nThey are camped on your lawn and the leader is waving a list of demands written on a pizza box.'
    ),
    "options": [
        {
            "label": "Make a deal",
            "key": "negotiate",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pet_raccoon_car",
                                "option": "politely_evict_it",
                                "outcome": "success",
                            }
                        ],
                    },
                    "success": "The leader brings out your old letter telling it to leave, now in a frame. 'You were very polite,' the raccoon says, more or less. You agree to one bin night a week.",
                    "failure": "The leader has kept your old letter and has now read the small writing. You accidentally hand over your kitchen on bank holidays.",
                },
            ],
            "description": "Read the pizza box. Seriously consider it.",
            "critical_success": "The deal is so fair that the raccoons throw you a parade. The band plays your favourite song and they promise to keep the bins tidy for ever.",
            "success": "You agree to one bin night a week when they can do what they like. The raccoons sign the deal with muddy paw prints. Peace at last.",
            "mild_success": "You strike a deal, but they insist on one extra clause: Sunday lunch at yours, once a month. At least they bring a pudding.",
            "mild_failure": "Talks drag on for six hours. You sign nothing, they eat your sandwiches, and the banner is still up when you go to bed.",
            "failure": "You accidentally agree to rule 7, which hands over your kitchen on bank holidays. They have already started painting it.",
            "critical_failure_effects": {"stress": 35},
            "critical_failure": "You sign rule 12 by mistake, which says the raccoons now own your home. You may stay as long as you take the bins out.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-L", "social": "+M"},
        },
        {
            "label": "Join the protest",
            "description": "Honestly, they make some good points.",
            "critical_success": "Your exciting speech is shared all over the internet. The council sets up a group for raccoon rights and you're voted its first leader. The band plays a song about you.",
            "success": "You grab a placard and march with them. The local paper runs a heart-warming photo. You are elected honorary raccoon.",
            "mild_success": "You march with them and make the local paper, but you're blurred and the caption calls you 'unidentified raccoon'.",
            "mild_failure": "You march for two hours before realising the protest is against you. Specifically, your bins.",
            "failure": "The police arrive and, after a quick look, decide you are the ringleader. The raccoons all deny knowing you.",
            "critical_failure_effects": {"stress": 25, "social": -15},
            "critical_failure": "You're arrested mid-chant and the raccoons refuse to pay your bail. The marching band plays a sad song outside the police station all night.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "standing": {"critical_success": {"council": "+2"}},
        },
        {
            "label": "Beat them at being raccoons",
            "key": "out_raccoon_them",
            "description": "Climb into their bin. Show who is boss.",
            "critical_success": "You climb in, eat a fish finger in one gulp and hiss perfectly. The raccoons bow, pack up the band and leave your lawn cleaner than they found it.",
            "success": "You eat a cold chip out of the bin while staring straight at them. The raccoons, horrified and amazed, leave at once.",
            "mild_success": "You win, but only just. The raccoons leave, and the leader takes your bin lid as a trophy. You now have an open bin.",
            "mild_failure": "The raccoons watch your bin performance politely and give it six out of ten. They stay, but move to the far edge of the lawn.",
            "failure": "You get stuck in the bin. The raccoons put the lid on and roll you down the street to the sound of the marching band.",
            "critical_failure": "You climb into the bin just as the bin lorry arrives. You get a very bumpy ride to the tip while the marching band plays you off.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S", "stress": "-M"},
        },
        {
            "label": "Start a raccoon business",
            "description": "That marching band is very good.",
            "critical_success": "The raccoon band tours the country and gets a record deal. Your 20 percent of a number one song is very welcome. They wear matching sparkly outfits.",
            "success": "You book the raccoon band for weddings and birthdays. Everyone loves them. You take a fair 20 percent, and it brings in money regularly.",
            "mild_success": "The band is a hit at weddings but eats the buffet at every one. After paying for the damage, you make a small profit.",
            "mild_failure": "The band's first gig is a children's party. They play beautifully and leave with all the presents. You refund the parents.",
            "failure": "The band goes on strike before their first gig, demanding better snacks. You end up paying for a buffet nobody else eats.",
            "critical_failure": "The band steals Mayor {mayor}'s chain at their first gig and goes on the run. The police would like a word with the manager. That's you.",
            "conditions": {"money": {"min": 30}},
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "standing": {"critical_failure": {"council": "-2"}},
            "sets": {"income": "+1"},
        },
    ],
}
