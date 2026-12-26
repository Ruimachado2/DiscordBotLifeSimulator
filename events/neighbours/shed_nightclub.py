# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_molar_presents [neighbours/molar_presents.py]: become_the_dj on a win (in 5 to 12 days)
# --- End of story links ---

# The Shed Nightclub

EVENT = {
    "id": "neighbour_shed_nightclub",
    "stages": ["teen", "young_adult"],
    "title": "The Shed Nightclub",
    "description": (
        "Your neighbour, a quiet retired dentist called Mr Huxley, has "
        "turned his garden shed into a nightclub. It's called "
        "'MOLAR'. There's a velvet rope, a bouncer (his wife) and a strobe "
        "light made from a bike lamp.\n\n"
        "The queue goes round the block. Mr Huxley spots you over the "
        "fence and gives you a thumbs up."
    ),
    "options": [
        {
            "label": "Join the queue",
            "description": "Get in. Get down.",
            "critical_success": "You're waved in as a VIP. You dance until dawn and Mr Huxley names a cocktail after you. It tastes of mouthwash.",
            "success": "Best night out of your life, eight metres from home. You crawl home over the fence at 4am.",
            "mild_success": "You get in and dance a bit. It's very crowded, and smells of compost, but it's fun.",
            "mild_failure": "You're turned away for wearing trainers. They're the only shoes you own.",
            "failure": "Mrs Huxley asks for ID and, despite living next door, refuses to believe you live next door.",
            "critical_failure": "You get in, slip on the dance floor and take out the strobe light. The club closes. Everyone knows why.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Stage-dive off the shed roof",
            "description": "The crowd will catch you. Probably.",
            "critical_success": "The crowd catches you, passes you around the garden and drops you gently into a deckchair. You're a legend.",
            "success": "You surf the crowd all the way to the bird table. Everyone cheers.",
            "mild_success": "The crowd catches most of you. Your legs land in the pond, but the rest is fine.",
            "mild_failure": "The crowd parts like the sea. You land in the strawberries.",
            "failure": "The crowd isn't looking. You land on the patio.",
            "critical_failure": "You leap off the shed roof straight into Mr Huxley's compost heap, which turns out to be much deeper than it looks.",
            "checks": {"fitness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Stage-dived off a shed into a bottomless compost heap",
        },
        {
            "label": "Become the DJ",
            "description": "You have a playlist. It's ready.",
            "critical_success": "Your set brings the shed to its knees. A real club offers you a weekly slot.",
            "success": "The dance floor goes wild. Mr Huxley pays you in cash and a free check-up.",
            "mild_success": "Your set is fine. People dance, politely. Someone asks for a song you've never heard of.",
            "mild_failure": "You play a slow song by mistake. Everyone pairs off, and you're left alone in the DJ booth.",
            "failure": "Your playlist is mostly sea shanties. The crowd boos you off the shed.",
            "critical_failure": "You knock the extension lead into the pond. The shed goes dark. The pond lights up.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Go to bed with earmuffs",
            "description": "You've got work. Or school. Or a life.",
            "critical_success": "You sleep through it all and wake up refreshed. The street is a mess and you feel superior.",
            "success": "A good night's sleep despite the bass. Mr Huxley leaves you a thank-you toothbrush.",
            "mild_success": "You get some sleep. You dream about molars.",
            "mild_failure": "The bass rattles your bed across the room. You wake up in the wardrobe.",
            "failure": "You lie awake all night counting every beat. There are a lot of them.",
            "critical_failure": "The party moves into your garden while you sleep. You wake up to a conga line in your kitchen.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+S"},
        },
    ],
}
