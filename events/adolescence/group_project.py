# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rebel_group_project [adolescence/after_rebel_group_project.py]: make_the_group_do_their_bits on a win (in 2 to 8 days)
#   after_rebel_group_project_badly [adolescence/after_rebel_group_project_badly.py]: make_the_group_do_their_bits on a loss (in 2 to 8 days)
# --- End of story links ---

# The Group Project

EVENT = {
    "id": "rebel_group_project",
    "stages": ["teen"],
    "title": "The Group Project",
    "description": (
        "Your group project is due tomorrow. So far, the group has done a title page, a lot of arguing and a drawing of a horse.\n\n"
        "The project is about the Industrial Revolution. The horse is not relevant."
    ),
    "options": [
        {
            "label": "Do the whole thing yourself",
            "description": "Heroic. Foolish. Tired.",
            "critical_success": "You work through the night and produce a masterpiece. The teacher reads it aloud and the group claims to have helped.",
            "success": "You finish it, after cold toast and a lot of tea. The group says thanks in the group chat.",
            "mild_success": "You finish most of it. The horse stays on the cover.",
            "mild_failure": "You run out of time and finish the last page in felt tip on the bus.",
            "failure": "You fall asleep on the keyboard and submit a page of the letter 'g'.",
            "critical_failure": "You accidentally delete the whole project and have to rebuild it from the horse.",
            "checks": {"intelligence": 1, "stress": -1},
            "failure_effects": {"happiness": "-S", "academics": "-S"},
            "effects": {"intelligence": "+M", "stress": "+S", "academics": "+M"},
        },
        {
            "label": "Make the group do their bits",
            "description": "Emails, lists and polite menace.",
            "critical_success": "You assign jobs with the air of a general. Everyone delivers and the group wins a gold sticker and a small round of applause.",
            "success": "The group does it, grumbling a bit. The result is a solid project and a surprisingly good diagram.",
            "mild_success": "The group does about half. The other half is the horse again.",
            "mild_failure": "Two of the group don't answer. A third sends a thumbs-up and nothing more.",
            "failure": "The group turns on you. You're now 'the boss', which is not a compliment.",
            "critical_failure": "The group holds a vote and puts you in charge of the horse.",
            "checks": {"social": 1, "intelligence": 1},
            "failure_effects": {"social": "-S", "academics": "-S"},
            "effects": {"social": "+M", "intelligence": "+S", "academics": "+S"},
        },
        {
            "label": "Turn the horse into the whole project",
            "description": "Embrace the weirdness.",
            "critical_success": "The teacher is so impressed by 'The Horse and the Industrial Revolution' that it wins a school prize and the horse gets a mention in assembly.",
            "success": "The horse becomes a cultural symbol, and you get a mark for creativity and a polite round of applause.",
            "mild_success": "The teacher calls it 'unusual' and gives a mark that leaves room for improvement.",
            "mild_failure": "The teacher says the horse is not relevant, and she means it.",
            "failure": "The teacher fails the project and says she would like to speak to the horse's parents.",
            "critical_failure": "The head teacher pins the horse to the staff room wall as 'a warning'.",
            "checks": {"social": 1, "happiness": 1},
            "failure_effects": {"social": "-S", "academics": "-M"},
            "effects": {"happiness": "+M", "intelligence": "+XS", "academics": "+S"},
        },
        {
            "label": "Beg for an extension",
            "description": "Humble, desperate, convincing.",
            "critical_success": "The teacher is touched by your honesty and gives you a week, a hot chocolate and a sympathetic look. You finish with time to spare.",
            "success": "You get an extra day. It's enough, just about, and you sleep very well.",
            "mild_success": "You get an extension, but only until lunch. It's a start.",
            "mild_failure": "The teacher says no and tells you about her own school days, at length.",
            "failure": "The teacher says no in front of the whole class, with a pointing finger.",
            "critical_failure": "The teacher says no, and the horse is held up as a bad example. The class laughs at you and at the horse.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S", "academics": "+XS"},
        },
        {
            "label": "Bring in your science fair know-how",
            "description": "You've presented under pressure before.",
            "critical_success": "You run it like a science fair stand, with labels and a moving part. It's shown at parents' evening for years.",
            "success": "A tidy, confident project, and the horse gets a small, relevant cameo.",
            "mild_success": "It works, though it's mostly about how to make a project look finished.",
            "mild_failure": "Your moving part moves once, onto the floor.",
            "failure": "You bring the display board from the fair, still with its old title. Nobody lets it go.",
            "critical_failure": "Something on the display board erupts. The Industrial Revolution is evacuated.",
            "checks": {"intelligence": 1},
            "effects": {"academics": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "conditions": {"happened": [{"event": "school_science_fair", "outcome": "win"}]},
        },
    ],
}
