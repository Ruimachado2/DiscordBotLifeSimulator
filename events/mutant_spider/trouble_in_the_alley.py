# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   spider_handbag_lady [mutant_spider/handbag_lady.py]: step_in on a win (in 2 to 7 days), if its conditions hold
# --- End of story links ---

# Trouble in the Alley
# Final part of the mutant spider story.

EVENT = {
    "id": "spider_hero",
    "conditions": {"flags": ["spider_powers"]},
    "weight": 2,
    "once": True,
    "title": "Trouble in the Alley",
    "description": (
        "As you walk home, your new spider senses tingle. In a dark alley, two men have trapped an old woman and are grabbing at her handbag. Nobody else has noticed.\n\nYou could stop this. Nobody would ever know it was you."
    ),
    "options": [
        {
            "label": "Step in",
            "description": "You have the power to help.",
            "critical_success": "You stick both robbers to a wall with your web in seconds. The woman hugs you, the street cheers, and a pigeon on the roof seems to salute you.",
            "success": "The robbers run off, terrified. The woman calls you her guardian angel.",
            "mild_success": "The robbers run away, but take the handbag with them. The woman thanks you anyway and gives you a slightly furry hard sweet.",
            "mild_failure": "You trip over a bin and the robbers get away, but the woman keeps the handbag, because she was hitting them with it the whole time. You get one bruise.",
            "failure": "You hold back too much and one of them gets a punch in.",
            "critical_failure": "You leap in heroically, stick to a drainpipe by accident and dangle there while the muggers take your wallet too. The woman calls an ambulance. For you.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "social": "+M", "health": "-S", "stress": "+S"},
            "sets": {"personality": {"daring": "+1"}},
            "money_lost": {"critical_failure": "-S"},
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "The muggers see the knitted suit with your initial on and run. The woman asks for the pattern.",
                    "failure": "A loose thread catches on a bin, and one of them gets a punch in while you unravel.",
                },
            ],
        },
        {
            "label": "Call the police",
            "description": "Powers or not, let the professionals handle it.",
            "critical_success": "The police arrive with sirens, a dog and a helicopter. Both muggers are caught, and the woman insists the officers take your photo for the paper.",
            "success": "The police arrive in minutes and catch both muggers.",
            "mild_success": "The police catch one mugger. The other escapes over a fence and leaves a shoe behind. An officer promises to find its owner.",
            "mild_failure": "The police turn up at the wrong alley. By the time they find the right one, the muggers are gone and the woman is giving them directions.",
            "failure": "By the time the police arrive, the muggers are long gone.",
            "critical_failure": "The police arrive, notice your strangely sticky hands and arrest you instead. It takes three hours and one very confused pensioner to sort it out.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
        },
        {
            "label": "Fight crime in a mask",
            "key": "become_a_masked_vigilante",
            "description": "Put on a mask. This is only the beginning.",
            "critical_success": "You swing in masked and stop the muggers before they can blink. A news helicopter films the lot. The city has a new hero, and nobody knows it's you.",
            "success": "The local news can't stop talking about the mysterious masked hero!",
            "mild_success": "You stop the muggers, but your mask slips over your eyes and you also web a postbox. The papers praise a brave but deeply confused hero.",
            "mild_failure": "You swing in, hit a washing line and land in a heap. The muggers flee laughing, and you limp home with a sprained wrist and someone's socks.",
            "failure": "You trip over your homemade cape. The muggers laugh as they run.",
            "critical_failure": "Your web snaps two storeys up. You crash through three awnings, a fruit stall and a skip, and wake up in hospital in a cast and most of the cape.",
            "conditions": {"health": {"min": 50}},
            "checks": {"health": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+M", "stress": "+M", "health": "-M"},
            "failure_effects": {"health": "-XXL", "happiness": -15},
            "deadly": "Tripped over their own cape mid-rescue. A hero to the end",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_nans_costume"]},
                    "success": "The local news can't stop talking about the masked hero in the lovely knitwear.",
                    "failure": "The wool snags, you unravel and the muggers laugh as they run.",
                },
            ],
        },
        {
            "label": "Walk away",
            "description": "It's not your problem.",
            "critical_success": "As you turn away, a flowerpot falls on one mugger and the other runs off. You decide to believe that was your spider-sense.",
            "success": "Someone else steps in. You tell yourself it worked out fine.",
            "mild_success": "Someone else steps in and it works out fine. You still lie awake wondering what you could have done, but the guilt never really arrives.",
            "mild_failure": "You hear later that the woman got the bag back alone, and has told everyone about a 'shifty-looking person' who walked straight past.",
            "failure": "You see the woman on the news the next day. The guilt is crushing.",
            "critical_failure": "The woman from the alley turns out to live next door. Every morning, for the rest of your life, you get a long, silent stare over the fence.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-XS", "happiness": "+XS"},
        },
    ],
}
