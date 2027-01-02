# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   radio_behind_the_glass [local_radio/behind_the_glass.py]: run_the_sound_desk on high failure (in 1 to 3 days)
# --- End of story links ---

# Youth Takeover Hour

EVENT = {
    "id": "radio_school_takeover",
    "stages": ["teen"],
    "title": "Youth Takeover Hour",
    "description": "Once a year Puddle FM lets the young people take over for an hour. The adults stand behind the glass looking frightened.",
    "options": [
        {
            "label": "Read the news",
            "description": "In your deepest voice.",
            "critical_success": "You sound so grown-up that a pensioner writes in to ask if you're single-handedly running the BBC.",
            "success": "Clear, calm and no giggling. The station is amazed.",
            "mild_success": "Fine until you reach the word 'allotment'.",
            "mild_failure": "You read yesterday's news.",
            "failure": "You can't stop laughing from the first headline.",
            "critical_failure": "You announce a duck shortage that doesn't exist. There's panic at the pond.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Do a comedy phone prank",
            "description": "On the chip shop.",
            "critical_success": "The chip man plays along so brilliantly that it wins a local award and free chips for life.",
            "success": "A gentle, very funny call. Everyone's delighted.",
            "mild_success": "It's mildly funny and mostly silence.",
            "mild_failure": "He recognises your voice.",
            "failure": "He recognises your voice and tells the whole queue.",
            "critical_failure": "It isn't the chip shop. It's the tax office.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "personality": {
                    "daring": {
                        "min": 1,
                    },
                },
            },
            "sets": {
                "flags": ["mood_smug"],
            },
        },
        {
            "label": "Run the sound desk",
            "description": "Playing with the sliders is fun.",
            "critical_success": "You mix it so well that the engineer asks you to teach him.",
            "success": "Very smooth. Not one crackle.",
            "mild_success": "Good, apart from a squeal at the start.",
            "mild_failure": "You mute the newsreader for most of the news.",
            "failure": "You leave the mics on during a very frank chat about teachers, nurses and the adults behind the glass.",
            "critical_failure": "You pull the wrong lead and the whole street goes dark.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
