# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   job_wilf_returns [weird_jobs/wilf_returns.py]: help_him_build_a_better_one on a win (in 5 to 12 days)
# --- End of story links ---

# The Sandcastle Surveyor

EVENT = {
    "id": "job_sandcastle_surveyor",
    "faction": "council",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Sandcastle Surveyor",
    "description": "The seaside council has hired you to check that every sandcastle on the beach is safely built. You carry a clipboard, a tiny hard hat and a bucket of rules.\n\nToday's biggest castle belongs to a seven-year-old called Wilf, who has built a moat, a drawbridge and a very detailed bank.",
    "options": [
        {
            "label": "Inspect it properly",
            "description": "Take the job seriously.",
            "critical_success": "You write a thorough report, praise the drawbridge and hand Wilf a certificate. His parents cry. The council frames the report.",
            "success": "Wilf stands proud as you pass the bank. You get a gold sticker, because he made one for you.",
            "mild_success": "You find two minor flaws and fix one with a spade. Wilf is satisfied.",
            "mild_failure": "You spend an hour on the moat and the tide comes in. The report is soggy.",
            "failure": "You step on the drawbridge by mistake. Wilf stares at you in dead silence.",
            "critical_failure": "Your inspection takes so long the tide takes the whole castle. Wilf files a formal complaint, in crayon.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Condemn it for dramatic effect",
            "description": "Lots of rules and a red crayon.",
            "critical_success": "The condemned notice is read aloud by a crowd and applauded. Wilf is thrilled, and you are asked to do it again.",
            "success": "You announce that the castle is not safe to live in, and the crowd gasps. Wilf loves it.",
            "mild_success": "A few people clap. Wilf asks for a second opinion.",
            "mild_failure": "Wilf's dad asks to see your licence. You show him a bus pass.",
            "failure": "Wilf cries and you have to buy him an ice cream to settle it.",
            "critical_failure": "The whole beach turns on you in disgust. A gull steals your hard hat.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "money": "-XS", "stress": "+S"},
        },
        {
            "label": "Help him build a better one",
            "conduct": "kind",
            "description": "Roll up your sleeves.",
            "critical_success": "Together you build a magnificent sand palace and the town newspaper takes a photo. You are called a hero of the shore.",
            "success": "The two of you build a very decent tower. Wilf declares you his 'second-in-command'.",
            "mild_success": "The tower is a bit lopsided, but you both love it.",
            "mild_failure": "You dig too deep and the hole fills with water. The tower leans over as if it is tired.",
            "failure": "Your side collapses and takes half of Wilf's with it. He tells you exactly what he thinks of you.",
            "critical_failure": "The great tower falls, with you under it. By the time Wilf has fetched his dad with a spade, it is too late to save you. Wilf puts a flag on top.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+M", "fitness": "+XS", "social": "+S"},
            "deadly": "Buried under a badly built sandcastle",
        },
        {
            "label": "Take a long lunch",
            "description": "The sand can wait.",
            "critical_success": "A very long lunch, an enormous ice cream and a perfect sunny afternoon. Nobody even notices you are gone.",
            "success": "You eat a pasty on the sea wall and watch the tide. It is a lovely hour.",
            "mild_success": "The pasty is a good one. The beach is fine without you.",
            "mild_failure": "A seagull takes half the pasty, and your good mood goes with it.",
            "failure": "The boss turns up while you are eating and asks what you are inspecting. 'The pasty,' you say.",
            "critical_failure": "The whole beach floods in your absence and nobody knows who is to blame. It is you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S", "money": "-XS"},
        },
    ],
}
