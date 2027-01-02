# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_tree_for_mayor [cast/tree_for_mayor.py]: run_the_campaign on mild success or high success (in 5 to 15 days)
# --- End of story links ---

# The talking tree did well enough at the polls to start holding surgeries.

EVENT = {
    "id": "cast_tree_surgery",
    "title": "The Tree Holds Office Hours",
    "stages": ["adult"],
    "description": "Ever since the election, people have been queueing in your garden to tell {tree} about holes in the road. It didn't really win anything. Nobody has had the heart to tell the people in the queue, or the tree.\n\n{tree} would like a word with its campaign manager.",
    "once": True,
    "conditions": {"cast": {"tree": {"min": 1}}},
    "after": {
        "event": "cast_tree_for_mayor",
        "option": "run_the_campaign",
        "outcome": ["success", "mild_success"],
        "in_days": [5, 15],
    },
    "options": [
        {
            "label": "Manage the queue",
            "description": "Give out tickets, like at a shop counter.",
            "critical_success": "Every pothole is written down and, amazingly, the council fixes three. The whole garden cheers {tree}.",
            "success": "The queue moves. {tree} listens beautifully and promises nothing, like a professional.",
            "mild_success": "Most people leave happy. One leaves with a conker.",
            "mild_failure": "You run out of tickets and start using leaves. {tree} takes offence.",
            "failure": "The queue tramples the flower beds and you're blamed for the drainage.",
            "critical_failure": "The queue turns on the campaign manager. That's you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+XS"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "sets": {"cast": {"tree": "+1"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
        {
            "label": "Break it to the tree gently",
            "description": "Someone has to.",
            "critical_success": "{tree} says it knew. It only wanted people to visit. You have a very good afternoon, and agree on Sundays.",
            "success": "{tree} takes it with dignity and drops one leaf.",
            "mild_success": "It asks for a recount. Of the squirrels.",
            "mild_failure": "It pretends not to hear, which is easy for a tree.",
            "failure": "{tree} recites your diary to the whole queue in protest.",
            "critical_failure": "{tree} announces it is standing as an independent, against you.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"tree": "-2"}},
        },
        {
            "label": "Go out for the day",
            "description": "It's an elected representative. Sort of. It can cope.",
            "critical_success": "You come home to find the queue has formed a gardening club and weeded everything.",
            "success": "A peaceful day. The queue has gone home by teatime.",
            "mild_success": "The queue has left you some jam.",
            "mild_failure": "The queue has left you some forms.",
            "failure": "{tree} has appointed the squirrel in your place.",
            "critical_failure": "You come home to a protest about your absence. The placards are very neat.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
            "failure_sets": {"cast": {"tree": "-1"}},
        },
    ],
}
