# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_mistaken_pop_star [celebrity_encounters/mistaken_for_pop_star.py]: tell_the_truth on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_mistaken_pop_star, when "tell_the_truth" went well.

EVENT = {
    "id": "after_celeb_mistaken_pop_star_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_mistaken_pop_star",
        "option": "tell_the_truth",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Kaz Wants to Be Nobody",
    "description": "People in the pop world remember you as the one who honestly said you were not Kaz Moonbeam. Now the real Kaz wants help: **one quiet trip to the shops**, without being recognised.",
    "options": [
        {
            "label": "Share your ordinary style",
            "key": "lend_your_ordinariness",
            "description": "Coat, hat, dull face",
            "critical_success": "Kaz buys a whole weekly shop without one scream and weeps with joy. Your reward is enormous.",
            "success": "A peaceful trip and a generous thank-you.",
            "mild_success": "Only two people stare. Kaz counts that as a win.",
            "mild_failure": "Kaz's sparkly socks are spotted at the tills.",
            "failure": "You're both chased into the freezer aisle.",
            "critical_failure": "The crowd decides you're Kaz again and carries you off, and your shopping falls everywhere.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Be the decoy",
            "description": "Wear the scarf again",
            "critical_success": "You lead two thousand fans on a long happy chase while Kaz shops. It's the best day of your life.",
            "success": "The fans follow you happily. Job done.",
            "mild_success": "They work it out after ten minutes, but that's long enough.",
            "mild_failure": "You trip on the scarf.",
            "failure": "They aren't fooled and are cross about it.",
            "critical_failure": "You lose a shoe, the scarf and your voice, and get the bill for somebody else's flattened trolley.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Sell the story",
            "description": "The papers would love it",
            "critical_success": "The fee is huge, and Kaz loves your cheek and writes a song about you.",
            "success": "A nice cheque for very little.",
            "mild_success": "A small cheque and you feel a bit guilty.",
            "mild_failure": "They print your photo and call you the fake.",
            "failure": "The paper never pays and Kaz hears anyway.",
            "critical_failure": "Kaz's lawyers send a letter, a bill and a second letter about the bill.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
