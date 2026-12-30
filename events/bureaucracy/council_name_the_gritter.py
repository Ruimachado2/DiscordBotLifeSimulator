# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_name_the_gritter [bureaucracy/after_council_name_the_gritter.py]: campaign_for_gritty_mcgritface on a loss (in 2 to 8 days)
#   after_council_name_the_gritter_well [bureaucracy/after_council_name_the_gritter_well.py]: campaign_for_gritty_mcgritface on a win (in 2 to 8 days)
# --- End of story links ---

# Name the gritter

EVENT = {
    "id": "council_name_the_gritter",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Name the Council Gritter",
    "description": "The council has bought a new gritting lorry and wants the public to name it. The leading entry is currently Gritty McGritface, and the town hall is not happy about it.",
    "options": [
        {
            "label": "Enter a really clever name",
            "description": "Think hard.",
            "critical_success": "Your name wins by miles. It's painted on in gold and you get to ride in the cab, waving.",
            "success": "Your name wins. You'll hear it shouted across frozen mornings for years.",
            "mild_success": "Your name comes third, which earns a car sticker.",
            "mild_failure": "Someone else had the same idea, slightly better.",
            "failure": "Your entry is rejected as 'too much of a pun for a public vehicle'.",
            "critical_failure": "Your name turns out to mean something dreadful in Frog. There are demonstrations.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
        },
        {
            "label": "Campaign for Gritty McGritface",
            "description": "The people have spoken.",
            "critical_success": "A glorious landslide. Mayor {mayor} gives in, laughing, and hands you the first ceremonial shovel of grit.",
            "success": "Gritty McGritface it is. The town has never been so united.",
            "mild_success": "They compromise on 'Graham the Gritter'. It'll do.",
            "mild_failure": "The council quietly extends the vote until your side gets bored.",
            "failure": "The poll is declared void on the grounds of silliness.",
            "critical_failure": "Your campaign poster is so large it blocks the gritter in the depot on the first icy morning.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Name it after the mayor",
            "description": "A little flattery.",
            "critical_success": "Mayor {mayor} is so overcome that you're invited to tea every week until further notice.",
            "success": "Mayor {mayor} blushes and shakes your hand. It goes through without a vote.",
            "mild_success": "Mayor {mayor} likes it but feels they ought not to, and uses the middle name.",
            "mild_failure": "People assume you're after something.",
            "failure": "Mayor {mayor} thinks you're saying they're wide and slow.",
            "critical_failure": "The gritter breaks down at once, and the headline writes itself with your name under it.",
            "conduct": "shifty",
            "effects": {"social": "+S"},
        },
        {
            "label": "Go and look at the gritter",
            "description": "It's parked behind the town hall.",
            "critical_success": "The driver lets you pull the big lever. It's the most fun you've had in ages.",
            "success": "It's enormous and orange. You feel oddly safe.",
            "mild_success": "You see most of one wheel.",
            "mild_failure": "You're gritted lightly while admiring the back end.",
            "failure": "It drives off as you arrive.",
            "critical_failure": "You lean on a button and grit Mayor {mayor}'s parking space to a depth of two feet.",
            "effects": {"happiness": "+S", "fitness": "+XS"},
        },
    ],
}
