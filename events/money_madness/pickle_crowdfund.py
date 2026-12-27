# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_gherkin_and_tonic [money_madness/gherkin_and_tonic_opens.py]: any option except pretend_you_didn_t_see_it on a win (in 8 to 16 days)
# --- End of story links ---

# The Pickle Crowdfund

EVENT = {
    "id": "money_pickle_crowdfund",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pickle Crowdfund",
    "description": (
        "Your cousin Trevor has launched a crowdfunding page for his dream: a pickle shop "
        "called Gherkin & Tonic. He is thirty pounds short of his target and has messaged you "
        "four times, once in all capitals.\n\n"
        "The page features a drawing of a gherkin in a bow tie. The gherkin looks worried."
    ),
    "options": [
        {
            "label": "Back it with a fiver",
            "description": "For family.",
            "critical_success": "Your fiver tips the page over its target, and Trevor names a pickle after you. It's the good one, with dill.",
            "success": "You get a small thank-you pickle jar and Trevor beams.",
            "mild_success": "Trevor sends a card with a hand-drawn gherkin on it. Sweet.",
            "mild_failure": "The page stalls at ninety-eight per cent and Trevor blames the algorithm.",
            "failure": "The jar you get is mostly vinegar and an onion. You eat the onion.",
            "critical_failure": "The shop opens, shuts and reopens as a vape stall. Your fiver becomes a very sticky memory.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "-XS", "social": "+M"},
        },
        {
            "label": "Share it with everyone you know",
            "conduct": "kind",
            "description": "Free, and friendly.",
            "critical_success": "Your share goes round the world and by morning the page is at two hundred per cent. Trevor cries into a gherkin.",
            "success": "Thirty people chip in, thanks to you. Trevor says you're a legend.",
            "mild_success": "A handful of people back it, mostly out of pity.",
            "mild_failure": "Your aunt shares it with the wrong caption and people think it is a bakery.",
            "failure": "Your post is flagged as spam, and the word 'pickle' is now a bit awkward in your phone.",
            "critical_failure": "The post is shared by a stranger who adds 'fresh crypto' to the description. Trevor is not happy.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Give him business advice",
            "description": "You've read a few articles.",
            "critical_success": "Your advice is unexpectedly brilliant. Trevor changes the name to 'Pickle Palace' and it takes off.",
            "success": "Trevor takes some of your advice and the page gains a few backers.",
            "mild_success": "Trevor listens politely, then does exactly what he planned.",
            "mild_failure": "Your advice is mostly 'have you tried onions'. Trevor has.",
            "failure": "Trevor takes offence and doesn't speak to you until Christmas.",
            "critical_failure": "You accidentally tell him pickles are 'a bit niche', and he crosses you out of the will, which is a jar.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+XS", "social": "+XS"},
        },
        {
            "label": "Pretend you didn't see it",
            "conduct": "selfish",
            "description": "The messages are not that urgent.",
            "critical_success": "Trevor finds another backer and forgets all about you. A relief, and an excellent pickle.",
            "success": "The page reaches its target without you. Nobody ever asks.",
            "mild_success": "Trevor sends one more message, but it is mostly a joke about gherkins.",
            "mild_failure": "Trevor turns up in person with a jar and an expectant look.",
            "failure": "Trevor's mum phones you, which is worse than Trevor.",
            "critical_failure": "The page closes, unfunded, and Trevor's heartbreak is shared with the whole family chat, with screenshots.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-XS"},
        },
    ],
}
