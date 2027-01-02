# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   play_director_tantrum [amateur_dramatics/director_tantrum.py]: seize_the_director_s_chair on a win (in 2 to 8 days)
# May book:
#   then_play_director_tantrum [amateur_dramatics/then_play_director_tantrum.py]: credit_the_whole_cast on a win (in 2 to 8 days)
# --- End of story links ---

# Follows play_director_tantrum, when "seize_the_director_s_chair" went well.

EVENT = {
    "id": "after_play_director_tantrum",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "play_director_tantrum",
        "option": "seize_the_director_s_chair",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "The Critic Is Coming",
    "description": "Since you **took over the director's chair** and kept the show going, people treat you as a real theatre person. A critic from the parish newsletter now wants to interview you about your 'vision'.",
    "options": [
        {
            "label": "Give a grand interview",
            "description": "Use very big, clever words",
            "critical_success": "The piece calls you a genius. Ticket queues form and the old director sends flowers.",
            "success": "A glowing half page with a photograph in your scarf.",
            "mild_success": "It's printed, mostly correctly, beneath the jumble sale notice.",
            "mild_failure": "You're quoted saying the audience is 'optional'.",
            "failure": "The headline reads 'Local Person Has Vision, Seeks Help'.",
            "critical_failure": "You insult the tea ladies by accident and the cast stop speaking to you.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Credit the whole cast",
            "description": "It was a team effort, mostly",
            "critical_success": "The cast are so touched that they buy you an engraved clapperboard. Nobody has ever been so loved.",
            "success": "The article is warm and everyone brings in cake.",
            "mild_success": "The cast are pleased, apart from the one whose name was left out.",
            "mild_failure": "The critic only prints the part about the parrot.",
            "failure": "Everyone wants to know why they're listed below the prompter.",
            "critical_failure": "Each of them now thinks they are the director, all at once.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
        },
        {
            "label": "Refuse all publicity",
            "description": "An air of mystery",
            "critical_success": "The mystery sells out every seat. Nobody has seen anything like it.",
            "success": "The newsletter prints a picture of your shadow. Very mysterious.",
            "mild_success": "The critic writes about the biscuits instead.",
            "mild_failure": "The critic decides you've something to hide.",
            "failure": "He reviews a dress rehearsal through the window, during the fog.",
            "critical_failure": "He follows you round the shops asking about your silence.",
            "effects": {"stress": "-S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
