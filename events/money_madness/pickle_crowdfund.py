# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   money_gherkin_and_tonic [money_madness/gherkin_and_tonic_opens.py]: any option except pretend_you_didn_t_see_it on a win (in 8 to 16 days)
# --- End of story links ---

# The Pickle Crowdfund

EVENT = {
    "id": "money_pickle_crowdfund",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Pickle Shop Collection",
    "description": (
        "Your cousin Trevor has started an online page to collect money for his dream: a pickle shop called Gherkin & Tonic. He needs thirty pounds more and has sent you four messages, one of them all in capital letters.\n\nThe page has a drawing of a gherkin in a bow tie. The gherkin looks worried."
    ),
    "options": [
        {
            "label": "Give him a fiver",
            "key": "back_it_with_a_fiver",
            "description": "For family.",
            "critical_success": "Your fiver means he has enough, and Trevor names a pickle after you. It's the good one, with dill.",
            "success": "You get a small jar of pickles as a thank you, and Trevor smiles proudly.",
            "mild_success": "Trevor sends a card with a hand-drawn gherkin on it. Sweet.",
            "mild_failure": "The collection stops at ninety-eight per cent and Trevor blames the website.",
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
            "failure": "Your post is marked as junk, and your phone now acts strangely when you type 'pickle'.",
            "critical_failure": "A stranger shares your post and adds an advert for internet money to it. Trevor is not happy.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
        },
        {
            "label": "Give him business advice",
            "description": "You've read a few articles.",
            "critical_success": "Your advice is unexpectedly brilliant. Trevor changes the name to 'Pickle Palace' and it takes off.",
            "success": "Trevor takes some of your advice and a few more people give money.",
            "mild_success": "Trevor listens politely, then does exactly what he planned.",
            "mild_failure": "Your advice is mostly 'have you tried onions'. Trevor has.",
            "failure": "Trevor takes offence and doesn't speak to you until Christmas.",
            "critical_failure": "You accidentally say that not many people like pickles, and he removes you from his will. All he was leaving you was a jar.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+XS", "social": "+XS"},
        },
        {
            "label": "Pretend you didn't see it",
            "conduct": "selfish",
            "description": "The messages are not that urgent.",
            "critical_success": "Trevor finds another backer and forgets all about you. A relief, and an excellent pickle.",
            "success": "The collection reaches its goal without you. Nobody ever asks.",
            "mild_success": "Trevor sends one more message, but it is mostly a joke about gherkins.",
            "mild_failure": "Trevor turns up in person with a jar and an expectant look.",
            "failure": "Trevor's mum phones you, which is worse than Trevor.",
            "critical_failure": "The collection closes without enough money. Trevor shares his sadness with the whole family chat, with pictures of your messages.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-XS"},
        },
    ],
}
