# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_council_consultation [bureaucracy/after_council_consultation.py]: tick_gravel on a loss (in 2 to 8 days)
#   after_council_consultation_well [bureaucracy/after_council_consultation_well.py]: tick_gravel on a win (in 2 to 8 days)
# --- End of story links ---

# The roundabout consultation

EVENT = {
    "id": "council_consultation",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Council Wants Your Views",
    "description": "The council is consulting on what to put on the new roundabout. The choices are a giant teapot, a giant leek or 'tasteful gravel'. A man from the town hall is on your step with a clipboard and will not leave without an opinion.",
    "options": [
        {
            "label": "Argue for the teapot",
            "description": "Passionately.",
            "critical_success": "The teapot wins easily and pours real water. Coach trips come to see it.",
            "success": "The teapot it is. You pass it feeling you've shaped history.",
            "mild_success": "It's to be a teapot, but a very small one.",
            "mild_failure": "They choose a teapot lid. Just the lid.",
            "failure": "Gravel wins. The man writes your speech down as 'no strong view'.",
            "critical_failure": "Your argument is so long that the man moves in his camping chair and stays until dusk.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
        },
        {
            "label": "Suggest something better",
            "description": "Why stop at three?",
            "critical_success": "The council uses your whole idea. Mayor {mayor} shows it to the town and, for once, everybody likes it.",
            "success": "The man reads it twice and says, 'Oh, that's good.' It goes forward.",
            "mild_success": "It's added to the list under 'other', in small letters.",
            "mild_failure": "They like half of it. The roundabout gets a giant leek in a teapot.",
            "failure": "The man explains that there's no box for ideas.",
            "critical_failure": "Your suggestion is adopted as a joke and named after you.",
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Tick gravel",
            "description": "Get your afternoon back.",
            "critical_success": "It's the quickest consultation in the town's history. He's so grateful he gives you the clipboard's spare biro and a whole free afternoon.",
            "success": "He thanks you and goes. Peace.",
            "mild_success": "He goes, after one follow-up question about the colour of the gravel.",
            "mild_failure": "He has a second form, about the gravel.",
            "failure": "Your neighbours hear that you chose gravel. There are looks.",
            "critical_failure": "Yours is the only vote for gravel, and it's somehow in the local paper with your face.",
            "effects": {"stress": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Ask him in for a cup of tea",
            "description": "He looks like he needs one.",
            "critical_success": "Over two biscuits he tells you everything that goes on at the town hall. It's wonderful.",
            "success": "A nice chat. He leaves cheered and you leave the teapot box ticked.",
            "mild_success": "He drinks the tea and talks about parking.",
            "mild_failure": "He stays for a second pot.",
            "failure": "He spills his tea over the clipboard and looks to you to redo two hundred answers.",
            "critical_failure": "He won't go. He says it's the first chair anyone's offered him since spring.",
            "conduct": "kind",
            "effects": {"social": "+M"},
        },
    ],
}
