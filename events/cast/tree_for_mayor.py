# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_tree_surgery [cast/tree_in_office.py]: run_the_campaign on mild success or high success (in 5 to 15 days), if its conditions hold
# --- End of story links ---

# The talking tree runs for mayor of the town.

EVENT = {
    "id": "cast_tree_for_mayor",
    "faction": "council",
    "title": "The Tree Is Running for Mayor",
    "description": (
        "There are posters on every lamp post. 'VOTE {tree}: ROOTED IN THE COMMUNITY.' "
        "Underneath, in smaller print: 'Paid for by the poetry in your diary.'\n\n"
        "{tree} has been standing in the garden for years and has opinions about bus "
        "routes. It would like you to be its campaign manager."
    ),
    "conditions": {"cast": {"tree": {"min": 1}}},
    "stages": ["adult"],
    "weight": 3,
    "options": [
        {
            "label": "Run the campaign",
            "text_variants": [
                {
                    "conditions": {
                        "cast": {
                            "tree": "met",
                            "neighbour": "met",
                        },
                    },
                    "success": "{neighbour} puts {tree} on the front of the newsletter. It comes a respectable second.",
                    "failure": "{neighbour} has been watching the candidate through a telescope and prints everything. You lose a week and your voice.",
                },
            ],
            "description": "Every candidate needs someone to hold the leaflets.",
            "critical_success": "{tree} wins by a landslide. The town cheers. It gives a speech about leaves, and you are made Deputy Mayor of Shrubs.",
            "success": "{tree} comes a respectable second, ahead of two people and a man in a hat.",
            "mild_success": "{tree} doesn't win, but the debate goes well. It has the best manifesto.",
            "mild_failure": "{tree} loses its temper at a hustings and calls the rival 'a mere sapling'.",
            "failure": "The town is not ready for a tree in office. You lose a week and your voice.",
            "critical_failure": "{tree} is disqualified for 'not being a person'. It blames you, loudly, in rhyme.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"cast": {"tree": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
        {
            "label": "Write its speeches",
            "description": "Fewer poems. More policies.",
            "critical_success": "Your speech about the library brings the room to tears. {tree} cries sap. The library is saved.",
            "success": "The speeches go down well. {tree} takes all the credit, graciously.",
            "mild_success": "A few good lines. One about drains is remembered for years.",
            "mild_failure": "{tree} goes off script and reads your Year 9 poetry instead.",
            "failure": "The speech is too long. The audience leaves, apart from a very interested squirrel.",
            "critical_failure": "{tree} reads out your diary on stage. Somebody has recorded it.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "sets": {"cast": {"tree": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
        {
            "label": "Vote for the other candidate",
            "description": "It's a tree.",
            "critical_success": "Your candidate wins and promises to 'ask the tree about it'. The tree is honestly relieved.",
            "success": "You vote sensibly. {tree} rustles with disappointment, but understands.",
            "mild_success": "{tree} finds out you voted against it. It says nothing, but drops one leaf, slowly.",
            "mild_failure": "Your candidate wins, then turns out to be much worse. {tree} says it told you so.",
            "failure": "{tree} sulks all week. The garden goes very quiet and very dark.",
            "critical_failure": "{tree} drops every leaf on your doorstep in one night, with a note.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "failure_sets": {"cast": {"tree": "-2"}},
        },
        {
            "label": "Tell it trees can't run",
            "description": "Gently.",
            "critical_success": "{tree} takes it with great wisdom and decides to run for the school board instead, which it is allowed to do.",
            "success": "{tree} sighs, a long breath of leaves. It will 'consider its options'.",
            "mild_success": "{tree} thinks about it and says nothing, which is worse.",
            "mild_failure": "{tree} asks you to 'name the law'. You can't.",
            "failure": "{tree} hires a lawyer. It is a different tree.",
            "critical_failure": "{tree} is so hurt it recites all of your worst poems back at you, in order.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
    ],
}
