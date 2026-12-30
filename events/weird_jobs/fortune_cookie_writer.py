# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_fortune_cookie_writer [weird_jobs/after_job_fortune_cookie_writer.py]: make_the_fortunes_oddly_specific on a win (in 2 to 8 days)
#   after_job_fortune_cookie_writer_badly [weird_jobs/after_job_fortune_cookie_writer_badly.py]: make_the_fortunes_oddly_specific on a loss (in 2 to 8 days)
# --- End of story links ---

# Your Future Is Now (Your Job)

EVENT = {
    "id": "job_fortune_cookie_writer",
    "title": "Your Future Is Now (Your Job)",
    "description": (
        "You've been hired by Lucky Crunch Cookie Co. to write fortune "
        "cookie messages. The quota is 500 fortunes by Friday, and you've "
        "written three.\n\n"
        "One of them is just 'Hello'. Your boss says the cookies ship to "
        "every restaurant in the country on Monday."
    ),
    "options": [
        {
            "label": "Write genuinely wise fortunes",
            "description": "Pour your soul into tiny paper strips.",
            "critical_success": "Your fortunes are so wise a monastery orders ten thousand cookies for meditation. 'Your keys are in your other coat' becomes a national motto.",
            "success": (
                "Your fortunes are so profound that people start framing "
                "them. A philosophy professor cites 'You will find what you "
                "seek, probably under the sofa' in a lecture."
            ),
            "mild_success": "Your fortunes are profound, but you only finish 250. Half the country gets cookies that just say 'See other cookie'.",
            "mild_failure": "Your fortunes are wise, but a typo turns 'Fortune favours the bold' into 'Fortune favours the mould'. Sales of blue cheese soar.",
            "failure": (
                "You overthink it and write 500 fortunes that all say "
                "'Is anything truly real?' Diners nationwide have an "
                "existential crisis over their spring rolls."
            ),
            "critical_failure": "You accidentally print the same fortune 500,000 times: 'You will be disappointed by this cookie.' Every diner in the country agrees.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M", "money": "+XS"},
        },
        {
            "label": "Make the fortunes oddly specific",
            "description": "'Avoid the blue van on Tuesday.'",
            "critical_success": "Every single fortune comes true, including 'A goose will apologise to you'. The government asks you for next year's weather.",
            "success": (
                "Against all odds, your fortunes start coming true. A man "
                "really does find a sandwich in his left shoe. You are hailed "
                "as a prophet and get a pay rise."
            ),
            "mild_success": "Some of your fortunes come true. The rest are about geese. People are cautiously impressed and slightly worried about geese.",
            "mild_failure": "Nothing comes true, except that one diner avoided a blue van that turned out to be an ice cream van. They write in to complain about the missed ice cream.",
            "failure": (
                "People take them seriously. Every blue van in the country "
                "is avoided on Tuesday. Traffic grinds to a halt. A van "
                "drivers' association sends you a strongly worded letter."
            ),
            "critical_failure": "Your fortune 'Someone will ring you at 7:14' causes three million phone calls at 7:14. The network collapses and the outage is named after you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "money": "+XS", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {"cast": {"rival": "met"}},
                    "success": "One says '{rival} will sit on a trifle on Friday'. It comes true in front of witnesses, and you are hailed as a prophet.",
                    "mild_success": "One about {rival} half comes true: it was a flan. People are cautiously impressed.",
                    "failure": "{rival} opens one that names them, and brings the whole cookie tin round to discuss it.",
                }
            ],
        },
        {
            "label": "Copy-paste 'Help, I'm trapped'",
            "description": "Classic. Gets the job done.",
            "critical_success": "The cookies go viral worldwide. Lucky Crunch makes you Creative Director, with a beanbag throne and Fridays off forever.",
            "success": (
                "Customers find it hilarious and Lucky Crunch goes viral. "
                "Sales triple. Your boss calls you a marketing genius and "
                "you take the rest of the week off."
            ),
            "mild_success": "People find it funny, but your boss makes you write 500 replies saying 'I'm fine, thanks for asking'. It takes all weekend.",
            "mild_failure": "A few diners report it, and a very patient police officer pops round to check you're all right. You are. You give them a cookie.",
            "failure": (
                "A concerned diner calls the police. Officers raid the "
                "factory to rescue you. You are found eating cookies in a "
                "beanbag. It's very awkward for everyone."
            ),
            "critical_failure": "An international rescue team abseils through the factory skylight, live on the news. Your neighbours see it. You have to send the rescuers a fruit basket.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "+XS"},
        },
        {
            "label": "Hide a treasure map in them",
            "description": "One cookie. One map. One legend.",
            "critical_success": "The treasure hunt becomes a national holiday. You're on breakfast television, then lunchtime television, then a stamp.",
            "success": (
                "The nation goes treasure-hunting mad. The treasure is a "
                "biscuit tin full of your own fortunes. Everyone agrees it "
                "was worth it. You're on the evening news."
            ),
            "mild_success": "The map works, but only one person finds the treasure. They're thrilled, briefly famous and never once mention your name.",
            "mild_failure": "The map has a typo and sends everyone to a car park in Swindon. People have a picnic there anyway. It's quite nice.",
            "failure": (
                "You accidentally draw the map to your own house. Hundreds "
                "of people dig up your garden. One of them finds your "
                "neighbour's lost tortoise, so at least that's good."
            ),
            "critical_failure": "The map leads everyone to the factory, where they dig up the floor until the cookie line falls into the basement. Somehow, it's your face on the 'wanted' poster.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+L", "happiness": "+M"},
        },
    ],
}
