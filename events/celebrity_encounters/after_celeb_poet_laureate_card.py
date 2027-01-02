# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_poet_laureate_card [celebrity_encounters/poet_laureate_birthday_card.py]: buy_her_the_card_with_the_dog_on_it on a loss (in 2 to 8 days)
# May book:
#   then_celeb_poet_laureate_card [celebrity_encounters/then_celeb_poet_laureate_card.py]: read_all_twelve_pages on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_poet_laureate_card, when "buy_her_the_card_with_the_dog_on_it" went badly.

EVENT = {
    "id": "after_celeb_poet_laureate_card",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_poet_laureate_card",
        "option": "buy_her_the_card_with_the_dog_on_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Wrong Card",
    "description": "The **dog card you bought for the Poet Laureate** turned out to be completely the wrong kind of card. A thick envelope from Ottoline Marsh arrives: a twelve-page poem called 'On the Card'.",
    "options": [
        {
            "label": "Write a poem back",
            "description": "Answer in poetry",
            "critical_success": "She says you have real talent and prints your poem next to hers in a small book, with a fee for you.",
            "success": "She writes back warmly. All is forgiven.",
            "mild_success": "She forgives you, with corrections.",
            "mild_failure": "Your poem rhymes 'card' with 'card'.",
            "failure": "She sends back twenty-four pages.",
            "critical_failure": "Your poem is read out on the radio as an example of what not to do.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Send a proper apology card",
            "description": "Read the inside first",
            "critical_success": "She weeps with joy that it is so simple and sends a food basket.",
            "success": "A kind reply comes back at once.",
            "mild_success": "She accepts it, and you can hear her sigh in her reply.",
            "mild_failure": "It's a card for a new baby.",
            "failure": "It plays a tune, which she considers an attack.",
            "critical_failure": "It's another dog. She writes an entire book about you.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Read all twelve pages",
            "description": "Somebody ought to",
            "critical_success": "On page eleven is a line so lovely that it stays with you, and a book token falls out.",
            "success": "It's sad and rather beautiful. You feel wiser.",
            "mild_success": "You understand the main idea by page six.",
            "mild_failure": "You doze off and dream of accusing spaniels.",
            "failure": "It is all about you, and very accurate.",
            "critical_failure": "By the end you're weeping into your tea and can't face a newsagent.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
        },
    ],
}
