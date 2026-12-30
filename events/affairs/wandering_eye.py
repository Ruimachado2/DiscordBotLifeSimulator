# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_affair_wandering_eye [affairs/after_affair_wandering_eye.py]: tell_partner_about_the_flirting on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A Wandering Eye: the first step towards an affair (or an open relationship)

EVENT = {
    "id": "affair_wandering_eye",
    "weight": 8,
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"], "flags": ["-open_relationship"]},
    "title": "A Wandering Eye",
    "description": (
        "The new person at the coffee place remembers your order, laughs at "
        "your jokes and has started drawing little hearts in the foam.\n\n"
        "You are, technically, with {partner}. The foam heart is, technically, "
        "very well drawn."
    ),
    "options": [
        {
            "label": "Start a secret affair",
            "description": "What {partner} doesn't know can't hurt them. Probably.",
            "critical_success": "One coffee becomes dinner, dinner becomes a secret phone, and you are now living a double life with the grace of a film spy. Nobody suspects a thing.",
            "success": "You swap numbers under the counter. By the weekend you have a secret lover and a new reason to 'pop out for milk'.",
            "mild_success": "It starts, awkwardly, in the stockroom. You now have a secret lover and a very guilty face that you'll need to work on.",
            "mild_failure": "They laugh, kindly, and point at the photo of {partner} on your phone. Your coffee comes with no heart from now on.",
            "failure": "They turn you down in front of the whole queue. You start buying your coffee from a petrol station.",
            "critical_failure": "They turn you down, then screenshot your message for the café's social media page. It gets 4,000 likes and one very confused comment from your cousin.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_success": "It starts, awkwardly, behind the big recycling bins. You now have a secret lover and a very guilty face that you'll need to practise hiding.",
                }
            ],
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-M", "social": "-S"},
            "sets": {"lovers": "+1"},
        },
        {
            "label": "Ask {partner} about opening things up",
            "description": "A grown-up conversation. Bring snacks.",
            "critical_success": "{partner} has been thinking the same thing for months. You draw up the rules together on a napkin and celebrate with the best night in years.",
            "success": "After a long, honest talk, {partner} agrees: you're in an open relationship now, with rules on the fridge.",
            "mild_success": "{partner} agrees, slowly, with nineteen rules and a probation period. It's open. Ish.",
            "mild_failure": "{partner} says no, firmly, and spends the evening looking at you over the top of a book.",
            "failure": "{partner} says no, then asks who it is, then sleeps in the spare room.",
            "critical_failure": "{partner} says no and tells both your mothers. Sunday lunch is going to be long.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "sets": {"flags": ["open_relationship"]},
        },
        {
            "label": "Stay faithful",
            "description": "Enjoy the foam art. Go home.",
            "critical_success": "You tip well, go home and tell {partner} you love them. They cry a bit. It's a lovely evening.",
            "success": "You enjoy the coffee and go home to {partner} with a clear conscience and a pastry for them.",
            "mild_success": "You stay faithful, though you do now take the long route past the café.",
            "mild_failure": "You stay faithful, but you think about the foam heart more than is healthy.",
            "failure": "You stay faithful, then dream about the barista. {partner} asks why you said 'oat milk' in your sleep.",
            "critical_failure": "You switch cafés to avoid temptation, and the new one gives you food poisoning.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Tell {partner} about the flirting",
            "conduct": "honest",
            "description": "Honesty is the best policy, they say.",
            "critical_success": "{partner} finds it hilarious, comes with you the next morning, and tips the barista for 'good taste'. You've never felt closer.",
            "success": "{partner} laughs and says they're flattered on your behalf. Trust levels: high.",
            "mild_success": "{partner} is fine with it, but starts picking you up from the café. Every day.",
            "mild_failure": "{partner} goes quiet and starts asking where you've been. A lot.",
            "failure": "{partner} gets jealous, and the barista gets a one-star review written in a suspiciously familiar style.",
            "critical_failure": "{partner} marches into the café and has a 'word'. You are both banned. You had a loyalty card with nine stamps.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+XS"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
