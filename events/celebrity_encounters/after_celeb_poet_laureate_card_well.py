# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_poet_laureate_card [celebrity_encounters/poet_laureate_birthday_card.py]: buy_her_the_card_with_the_dog_on_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_poet_laureate_card, when "buy_her_the_card_with_the_dog_on_it" went well.

EVENT = {
    "id": "after_celeb_poet_laureate_card_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_poet_laureate_card",
        "option": "buy_her_the_card_with_the_dog_on_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Poem for You",
    "description": "Your dog card got the Poet Laureate out of trouble. Ottoline Marsh has written you a note: she's **writing a poem about you**, and needs to know what you're like.",
    "options": [
        {
            "label": "Tell her the truth",
            "description": "Even the bad parts",
            "critical_success": "The poem is so honest and so tender that it's read on the radio. She shares the fee.",
            "success": "A lovely little poem. You keep it by the kettle.",
            "mild_success": "It's nice, though she writes a lot about your slippers.",
            "mild_failure": "It's mostly about her again.",
            "failure": "It rhymes your name with something unfortunate.",
            "critical_failure": "It's published widely and everyone quotes the bit about your feet.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Invent a grand life",
            "description": "Lion tamer, pilot, spy",
            "critical_success": "She believes every word and the long poem wins a prize. You get a big share of the money and don't laugh once.",
            "success": "A thrilling poem about somebody who is nearly you.",
            "mild_success": "She cuts the lion, which was your best bit.",
            "mild_failure": "She asks to meet the lion.",
            "failure": "She notices that your story makes no sense and writes a poem about liars.",
            "critical_failure": "The paper checks the facts and you have to apologise at your own cost.",
            "critical_success_effects": {"money": 300},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Write her one instead",
            "description": "See how she likes it",
            "critical_success": "She weeps, frames it and calls it the first joyful thing she's read in years.",
            "success": "She's touched. 'You rhymed Ottoline,' she breathes.",
            "mild_success": "She likes one line very much.",
            "mild_failure": "She corrects it in red.",
            "failure": "She can't finish reading it.",
            "critical_failure": "She writes a very long public poem in reply, and none of it is kind.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
