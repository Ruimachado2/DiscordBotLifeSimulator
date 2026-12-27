# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_gull_remembers [seaside/gull_remembers.py]: chase on a loss (in 3 days)
# --- End of story links ---

# A Gull With a Grievance

EVENT = {
    "id": "sea_gull_grievance",
    "title": "A Gull With a Grievance",
    "description": (
        "You have just unwrapped a hot bag of chips on the promenade. A very large gull lands beside you, "
        "looks at the chips and then, for a long while, at you."
    ),
    "options": [
        {
            "label": "Chase it off",
            "description": "Flap your coat. Be bigger.",
            "key": "chase",
            "critical_success": "The gull flees in disgrace and a row of pensioners applaud you from a shelter.",
            "success": "It goes. You eat every chip in triumph.",
            "mild_success": "It goes, taking one chip as a matter of form.",
            "mild_failure": "It hops just out of reach and you lose half the bag flapping.",
            "failure": "It takes the whole bag and gives you a look you will not forget.",
            "critical_failure": "It brings friends. You lose the chips, a shoe and the respect of the promenade.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Offer one chip",
            "description": "Diplomacy.",
            "critical_success": "The gull accepts and guards you all afternoon like a small, furious butler.",
            "success": "One chip, one nod, peace.",
            "mild_success": "It takes the chip and hangs about hopefully.",
            "mild_failure": "It wanted the long one. You ate the long one.",
            "failure": "Word spreads. You are now feeding nine of them.",
            "critical_failure": "It takes the chip, the bag and the end of your finger.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Eat them all at once",
            "description": "It can't steal what you've swallowed.",
            "critical_success": "Gone in seven seconds. A man from the chip shop offers you a free bag out of pure awe.",
            "success": "You win, hot-mouthed and full.",
            "mild_success": "You manage most before your eyes start streaming.",
            "mild_failure": "Too hot. You do an open-mouthed dance while the gull helps itself.",
            "failure": "A chip goes down the wrong way and the gull waits politely for the rest.",
            "critical_failure": "You burn the roof of your mouth so badly you speak like a kettle all day.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
