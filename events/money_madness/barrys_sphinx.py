# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_actual_pyramid_scheme [money_madness/actual_pyramid_scheme.py]: invest_your_savings (in 8 to 16 days); offer_to_be_the_tour_guide, help_lay_the_capstone on a win (in 8 to 16 days)
# May book:
#   money_barrys_colossus [money_madness/barrys_colossus.py]: stage_an_intervention on a loss (in 6 to 14 days)
# --- End of story links ---

# Follows uncle Barry's literal pyramid scheme: he has learnt nothing and built a sphinx.

EVENT = {
    "id": "money_barrys_sphinx",
    "title": "Uncle Barry's Sphinx",
    "description": "Uncle Barry rings. 'Forget the pyramid,' he says. 'Pyramids are old news.' Behind the garden centre there is now a sphinx made of pallets, with Barry's own face on it, and he's looking for a second round of investors, starting with someone who's been involved before.",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": [
        {
            "event": "money_actual_pyramid_scheme",
            "option": "invest_your_savings",
            "in_days": [8, 16],
        },
        {
            "event": "money_actual_pyramid_scheme",
            "option": "offer_to_be_the_tour_guide",
            "outcome": "win",
            "in_days": [8, 16],
        },
        {
            "event": "money_actual_pyramid_scheme",
            "option": "help_lay_the_capstone",
            "outcome": "win",
            "in_days": [8, 16],
        },
    ],
    "options": [
        {
            "label": "Back the sphinx",
            "description": "You might get lucky this time.",
            "critical_success": "A film crew hires the sphinx for a fortnight. Barry pays you out in a bin bag of notes and calls you 'my visionary'.",
            "success": "Coach parties love it. Your stake comes back with a tidy bit on top.",
            "mild_success": "It draws a modest crowd. You get your money back and an ice cream.",
            "mild_failure": "It rains, and the face sags into an expression nobody will pay to see.",
            "failure": "The sphinx's nose falls on a parked car. Investors are liable for noses.",
            "deadly": "Stood too close to a flammable sphinx",
            "critical_failure": "The whole thing goes up like a bonfire, and you're inside the left paw, checking the glue. Barry says you were standing near it, which is true.",
            "effects": {"money": "+L", "happiness": "+S"},
            "failure_effects": {"money": "-L"},
            "difficulty": "hard",
        },
        {
            "label": "Stand at the door with a riddle",
            "description": "Sphinxes need riddles. Barry has none.",
            "critical_success": "Your riddle goes unsolved for a week and people pay again and again to try. You keep the takings.",
            "success": "A lovely little earner. The answer is 'a gherkin' and nobody gets it.",
            "mild_success": "A child solves it straight away, but the others enjoy it.",
            "mild_failure": "You forget the answer to your own riddle and have to refund a man.",
            "failure": "A goose solves it and demands the prize.",
            "critical_failure": "The riddle causes a fight in the queue and somebody pushes you into the sphinx's paw.",
            "effects": {"money": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Stage an intervention",
            "description": "Somebody in this family has to.",
            "critical_success": "Barry weeps, hugs you and takes up crazy golf instead. The family hails you as a hero and everyone chips in for your trouble.",
            "success": "He agrees to stop at one monument. Your mum sends a grateful cake.",
            "mild_success": "He agrees to think about it while sketching a lighthouse.",
            "mild_failure": "He says you've always lacked vision, ever since the pyramid.",
            "failure": "The talk turns into a planning meeting for a giant statue. You have to build the left leg.",
            "critical_failure": "Barry storms off inside the sphinx and won't come out until you apologise to it.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
            "checks": {"social": 1},
        },
        {
            "label": "Say you are washing your hair",
            "key": "say_you_re_washing_your_hair",
            "description": "For as long as it takes.",
            "critical_success": "The sphinx is declared unsafe that very afternoon. Your hair looks wonderful, and you were clearly right to stay away.",
            "success": "Barry accepts it. Family is family.",
            "mild_success": "He rings back in an hour to ask if it's dry.",
            "mild_failure": "He comes round to wait, with blueprints.",
            "failure": "He puts your name on the sphinx anyway, as a 'founding supporter', and the complaints come to you.",
            "critical_failure": "He builds the second sphinx with your face.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
