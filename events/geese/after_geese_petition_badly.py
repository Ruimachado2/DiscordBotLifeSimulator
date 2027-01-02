# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_petition [geese/petition.py]: read_all_forty_pages_first on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows geese_petition, when "read_all_forty_pages_first" went badly.

EVENT = {
    "id": "after_geese_petition_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_petition",
        "option": "read_all_forty_pages_first",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Right of Reply",
    "description": "You insisted on reading **all forty pages** of the goose's petition, and did it very badly. A group of geese has now arrived with a fresh copy, a chair for you and an hourglass.",
    "options": [
        {
            "label": "Sit the reading test",
            "description": "Every page, in order, no tea",
            "critical_success": "You finish with sand to spare and can quote page thirty. The geese bow, which almost never happens.",
            "success": "You read every page without a single mishap. The geese stamp their approval on your shoe.",
            "mild_success": "You finish, but only as the last grain of sand falls. The geese accept it, but don't quite trust you.",
            "mild_failure": "You get to page thirty-eight before the sand runs out. They let you summarise the rest, badly.",
            "failure": "You nod off on page twelve. The geese take the chair back with you still partly in it.",
            "critical_failure": "You sneeze on the hourglass and it smashes. The geese write down your full name, twice.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-XS"},
            "standing": {"critical_success": {"geese": "+1"}},
        },
        {
            "label": "Offer to type it up",
            "description": "Make them a clean copy",
            "critical_success": "Your typed edition is so handsome the geese order fifty copies and pay in shiny coins.",
            "success": "The geese admire the clean pages and leave you a shiny coin for your trouble.",
            "mild_success": "They like the typing but not the font. A small coin is left, grudgingly.",
            "mild_failure": "You can't type muddy footprints. They take half the pages and leave the rest on your mat.",
            "failure": "Your typing corrects their spelling. This was not asked for, and they honk about it at length.",
            "critical_failure": "You type 'gosling' as 'gasoline' all the way through. The geese stop talking to you and leave your lawn, leaving something nasty behind.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "standing": {"success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Apologise with a loaf",
            "description": "Bread speaks to them",
            "critical_success": "You present a seeded loaf with real humility. All is forgiven and the delegation poses for a portrait with you.",
            "success": "The bread is accepted and the matter is closed. They even fold up their own chair.",
            "mild_success": "They take the bread but leave the hourglass, as a reminder.",
            "mild_failure": "The loaf is sliced. They wanted it whole. Negotiations continue on your step.",
            "failure": "The crust is judged insulting. They eat it anyway and remain cross.",
            "critical_failure": "You bring crumpets. There is a long silence, and then there is honking until well after dark.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"mild_failure": "-XS", "failure": "-XS", "critical_failure": "-XS"},
            "standing": {"critical_success": {"geese": "+1"}, "critical_failure": {"geese": "-1"}},
        },
    ],
}
