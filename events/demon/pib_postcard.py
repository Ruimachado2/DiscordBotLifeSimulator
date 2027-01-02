# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   demon_bargain [demon/demon_bargain.py]: rip_up_the_contract on a win (in 10 to 30 days)
#   demon_dare [demon/demon_dare.py]: dare_him_back on a win (in 10 to 30 days)
#   demon_homesick [demon/demon_homesick.py]: help_him_pack_and_wave_him_off on a win (in 8 to 25 days)
#   demon_small_print [demon/demon_small_print.py]: rip_up_the_contract on a win (in 10 to 30 days)
# May book:
#   demon_pib_weekend [demon/pib_weekend.py]: any option except put_it_in_the_bin on a win (in 10 to 25 days), if its conditions hold
# --- End of story links ---

# A postcard from Pib, after he has gone home.

EVENT = {
    "id": "demon_pib_postcard",
    "title": "Wish You Were Here (You Wouldn't Like It)",
    "description": "A scorched postcard of a lake of fire lands on the mat. 'Home now,' says the back, in glittery red. 'Nobody here has a biscuit tin. Nobody here says oh PIB in that voice. Not that I care. Write or don't. P.'",
    "once": True,
    "conditions": {
        "flags": ["banished_pib", "-demon_haunting"],
    },
    "after": [
        {
            "event": "demon_homesick",
            "option": "help_him_pack_and_wave_him_off",
            "outcome": "win",
            "in_days": [8, 25],
        },
        {
            "event": "demon_small_print",
            "option": "rip_up_the_contract",
            "outcome": "win",
            "in_days": [10, 30],
        },
        {
            "event": "demon_bargain",
            "option": "rip_up_the_contract",
            "outcome": "win",
            "in_days": [10, 30],
        },
        {
            "event": "demon_dare",
            "option": "dare_him_back",
            "outcome": "win",
            "in_days": [10, 30],
        },
    ],
    "options": [
        {
            "label": "Send him a biscuit",
            "description": "Recorded delivery, fireproof envelope.",
            "critical_success": "A whole hamper of underworld sweets comes back, with 'I OWE YOU: NO PRANKS' written on the lid. It appears to be legally binding.",
            "success": "A sooty thank-you arrives. He's drawn you with horns, as a compliment.",
            "mild_success": "He replies that it arrived slightly toasted and therefore perfect.",
            "mild_failure": "It comes back unopened, then opened, then empty.",
            "failure": "The envelope catches fire on your doormat.",
            "critical_failure": "The biscuit is returned with teeth marks and an invoice.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
        },
        {
            "label": "Write him a long letter",
            "description": "News from the house.",
            "critical_success": "He frames it. You know this because he sends a photograph of himself pointing at it, crying.",
            "success": "He writes back four pages about his mum and one kind line about you.",
            "mild_success": "He sends a doodle. It's mostly you, falling over.",
            "mild_failure": "He returns it marked for spelling, in red glitter.",
            "failure": "He reads it aloud at a party and you can hear them laughing from here.",
            "critical_failure": "He thinks it's a contract and signs it too. You'll worry about that later.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+S",
            },
        },
        {
            "label": "Put it in the bin",
            "description": "Don't encourage him.",
            "critical_success": "The bin burps politely and that's the end of it. A calm, prankless week.",
            "success": "In it goes. Your keys stay exactly where you left them.",
            "mild_success": "You fish it out an hour later and put it on the shelf. Nobody needs to know.",
            "mild_failure": "It climbs back out of the bin.",
            "failure": "Another arrives, asking if the first one got there.",
            "critical_failure": "Forty arrive. All of them say FINE THEN.",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
        },
    ],
}
