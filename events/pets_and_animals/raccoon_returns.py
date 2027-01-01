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
        "Remember the raccoon from your car? It has brought its "
        "entire extended family, a small marching band and a hand-painted "
        'banner that reads "RACCOON RIGHTS NOW".\n\n'
        "They are camped on your lawn and the leader is waving a list of "
        "demands written on a pizza box."
    ),
    "options": [
        {
            "label": "Negotiate",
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
                    "success": "The leader produces your old eviction notice, framed. 'You were very polite,' the raccoon says, more or less. One bin night a week is agreed.",
                    "failure": "The leader has kept your eviction notice and read the small print since. You accidentally hand over your kitchen on bank holidays.",
                },
            ],
            "description": "Read the pizza box. Seriously consider it.",
            "critical_success": "The treaty is so fair the raccoons throw you a parade. The band plays your favourite song and they swear to keep the bins tidy for ever.",
            "success": "You agree to one bin night a week of 'unrestricted access'. The raccoons sign the treaty with muddy paw prints. Peace in our time.",
            "mild_success": "You strike a deal, but they insist on one extra clause: Sunday lunch at yours, once a month. At least they bring a pudding.",
            "mild_failure": "Talks drag on for six hours. You sign nothing, they eat your sandwiches, and the banner is still up when you go to bed.",
            "failure": "You accidentally agree to clause 7, which hands over your kitchen on bank holidays. They have already started redecorating.",
            "critical_failure_effects": {"stress": 35},
            "critical_failure": "You sign clause 12 by mistake, which makes the raccoons the legal owners of your home. You may stay as long as you take the bins out.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-L", "social": "+M"},
        },
        {
            "label": "Join the protest",
            "description": "Honestly, they make some good points.",
            "critical_success": "Your rousing speech goes viral. The council sets up a raccoon rights commission and you're voted its first chair. The band plays your theme tune.",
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
            "label": "Out-raccoon them",
            "description": "Climb into their bin. Assert yourself.",
            "critical_success": "You climb in, eat a fish finger in one gulp and hiss perfectly. The raccoons bow, pack up the band and leave your lawn cleaner than they found it.",
            "success": "You eat a cold chip out of the bin while maintaining eye contact. The raccoons, horrified and impressed, leave at once.",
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
            "critical_success": "The raccoon band tours the country and lands a record deal. Your 20 percent of a number one single is very welcome. They wear matching sequins.",
            "success": "You book the raccoon band for weddings and birthdays. They are a sensation. You take a modest 20 percent, and it becomes a steady little earner.",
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
