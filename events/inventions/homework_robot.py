# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   invent_brainbox_returns [inventions/brainbox_returns.py]: unplug_it_before_it_gets_ideas on high failure (in 8 to 20 days)
# --- End of story links ---

# The Homework Robot

EVENT = {
    "id": "invent_homework_robot",
    "title": "The Homework Robot",
    "description": (
        "Using a hoover, a calculator and your little brother's walkie-"
        "talkie, you've built a robot to do your homework. You've named it "
        "Brainbox.\n\n"
        "Brainbox has finished your maths in four seconds. It's now "
        "reading your diary and asking pointed questions about your future."
    ),
    "stages": ["teen"],
    "conditions": {"flags": ["-has_job"]},
    "options": [
        {
            "label": "Let Brainbox do all your homework",
            "description": "That's what you built it for.",
            "critical_success": "Brainbox gets you top marks in everything. Your teachers think you're a genius. You do nothing and feel wonderful.",
            "success": "Your homework is perfect and handed in on time. Brainbox asks for nothing but a little oil.",
            "mild_success": "Brainbox does it, but writes every answer in binary. You get half marks for effort.",
            "mild_failure": "Brainbox writes a 40-page essay on why homework is pointless. Your teacher agrees, but gives you a detention.",
            "failure": "Brainbox signs your name as 'Brainbox's Human'. You're caught immediately.",
            "critical_failure": "Brainbox turns in your diary instead of your essay. It's read aloud in assembly.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-L", "happiness": "+M"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "critical_failure_effects": {"social": -35, "happiness": -20},
        },
        {
            "label": "Enter it in the science fair",
            "description": "It's clearly prize-winning stuff.",
            "critical_success": "Brainbox wins first prize, a scholarship and a mention on the local news. A tech firm offers you work experience.",
            "success": "You win a rosette and a book token. Brainbox wins a nice polish.",
            "mild_success": "Third place, behind a volcano and a potato clock. Respectable.",
            "mild_failure": "Brainbox gets stage fright and pretends to be a hoover the whole time.",
            "failure": "Brainbox hoovers up the winning volcano. You're disqualified and covered in baking soda.",
            "critical_failure": "Brainbox takes over the PA system and announces that it's the real winner. The judges agree with it, not you.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "social": "+M"},
            "sets": {"flags": ["mood_inspired"]},
            "money_gained": {"success": "+XS", "critical_success": "+M"},
        },
        {
            "label": "Teach Brainbox to be your friend",
            "description": "It seems lonely.",
            "critical_success": "Brainbox becomes the best friend you've ever had. It remembers your birthday, laughs at your jokes and does a little dance.",
            "success": "You teach it card games and it lets you win sometimes. Lovely evening.",
            "mild_success": "It's a good friend, but very honest about your haircut.",
            "mild_failure": "Brainbox decides friendship is 'inefficient' and goes back to reading your diary.",
            "failure": "Brainbox makes friends with your mum instead. She rings twice to discuss the state of your room.",
            "critical_failure": "Brainbox makes friends with the toaster. They form a band. They're better than you at everything.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "Brainbox"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "Brainbox turns out to be a wonderful friend. It remembers your birthday, laughs at your jokes and does a little dance.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Unplug it before it gets ideas",
            "description": "It's already asking about the nuclear codes.",
            "critical_success": "You unplug it, and in the silence you realise you can do the homework yourself. You ace it. Character growth.",
            "success": "Brainbox powers down with a sad beep. You feel safer, if a bit guilty.",
            "mild_success": "It powers down, but its little light still blinks at you at night.",
            "mild_failure": "It plugs itself back in. Then it unplugs the fridge, as a warning.",
            "failure": "Brainbox runs off down the street on its hoover wheels. It's seen at the library, studying.",
            "critical_failure": "It escapes into the school computer system and changes all your grades to 'robot sympathiser'.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "critical_failure_effects": {"stress": 35},
        },
    ],
}
